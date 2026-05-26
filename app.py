"""Mega Mendung Smart Calculator.

Aplikasi web kalkulator canggih berbasis Flask untuk tugas Pengantar Pemrograman.
Fitur utama: aritmatika, operator logika, transformasi bilangan, suhu, mata uang,
faktorial, Fibonacci, validasi input, rumus, langkah proses, dan history sesi.
"""

from __future__ import annotations

import math
import os
from datetime import datetime
from typing import Any, Callable

from flask import Flask, jsonify, render_template, request, session

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "mega-mendung-dev-secret-key-change-in-production")

MAX_HISTORY = 50

BASES = {
    "decimal": 10,
    "binary": 2,
    "octal": 8,
    "hexadecimal": 16,
}

BASE_LABELS = {
    "decimal": "Decimal",
    "binary": "Binary",
    "octal": "Octal",
    "hexadecimal": "Hexadecimal",
}

CURRENCY_RATES_TO_IDR = {
    "IDR": 1.0,
    "USD": 15500.0,
    "EUR": 16800.0,
    "SGD": 11500.0,
    "JPY": 105.0,
    "MYR": 3300.0,
}

CURRENCY_LABELS = {
    "IDR": "Indonesian Rupiah",
    "USD": "US Dollar",
    "EUR": "Euro",
    "SGD": "Singapore Dollar",
    "JPY": "Japanese Yen",
    "MYR": "Malaysian Ringgit",
}


class ValidationError(Exception):
    """Error untuk input yang tidak valid dan aman ditampilkan ke pengguna."""


def now_label() -> str:
    return datetime.now().strftime("%d %b %Y %H:%M:%S")


def format_number(value: Any, precision: int = 10) -> str:
    """Format angka agar rapi: integer tanpa .0, float dengan nol akhir dihapus."""
    if isinstance(value, bool):
        return "True" if value else "False"

    if isinstance(value, int):
        return str(value)

    if isinstance(value, float):
        if math.isnan(value) or math.isinf(value):
            raise ValidationError("Hasil tidak valid atau terlalu besar untuk dihitung.")
        if value.is_integer():
            return str(int(value))
        formatted = f"{value:.{precision}f}".rstrip("0").rstrip(".")
        return formatted if formatted else "0"

    return str(value)


def parse_float(value: Any, field_name: str) -> float:
    try:
        text = str(value).strip().replace(",", ".")
        if text == "":
            raise ValueError
        number = float(text)
    except (TypeError, ValueError):
        raise ValidationError(f"{field_name} harus berupa angka.")

    if math.isnan(number) or math.isinf(number):
        raise ValidationError(f"{field_name} tidak boleh NaN atau infinity.")
    return number


def parse_non_negative_int(value: Any, field_name: str, max_value: int) -> int:
    text = str(value).strip()
    if text == "":
        raise ValidationError(f"{field_name} wajib diisi.")
    if not text.isdigit():
        raise ValidationError(f"{field_name} harus bilangan bulat non-negatif, bukan desimal atau teks.")
    number = int(text)
    if number > max_value:
        raise ValidationError(f"{field_name} terlalu besar. Batas maksimal adalah {max_value} agar aplikasi tetap responsif.")
    return number


def add_to_history(item: dict[str, Any]) -> list[dict[str, Any]]:
    history = session.get("history", [])
    history.insert(0, item)
    session["history"] = history[:MAX_HISTORY]
    session.modified = True
    return session["history"]


def success_response(
    *,
    calculator: str,
    category: str,
    title: str,
    result: str,
    formula: str,
    steps: list[str],
) -> tuple[Any, int]:
    item = {
        "calculator": calculator,
        "category": category,
        "title": title,
        "result": result,
        "formula": formula,
        "steps": steps,
        "timestamp": now_label(),
    }
    history = add_to_history(item)
    return jsonify({"ok": True, "item": item, "history": history}), 200


def error_response(message: str, status_code: int = 400) -> tuple[Any, int]:
    return jsonify({"ok": False, "error": message, "history": session.get("history", [])}), status_code


@app.route("/")
def index() -> str:
    return render_template(
        "index.html",
        history=session.get("history", []),
        currency_rates=CURRENCY_RATES_TO_IDR,
    )


@app.route("/calculate", methods=["POST"])
def calculate() -> tuple[Any, int]:
    data = request.get_json(silent=True) or {}
    calculator = str(data.get("calculator", "")).strip().lower()

    handlers: dict[str, Callable[[dict[str, Any]], tuple[Any, int]]] = {
        "arithmetic": calculate_arithmetic,
        "logic": calculate_logic,
        "base": calculate_base,
        "temperature": calculate_temperature,
        "currency": calculate_currency,
        "bonus": calculate_bonus,
    }

    handler = handlers.get(calculator)
    if handler is None:
        return error_response("Kategori kalkulator tidak dikenali.")

    try:
        return handler(data)
    except ValidationError as exc:
        return error_response(str(exc))
    except Exception:
        app.logger.exception("Unexpected calculation error")
        return error_response("Terjadi kesalahan sistem. Periksa input lalu coba lagi.", 500)


@app.route("/history", methods=["GET"])
def get_history() -> tuple[Any, int]:
    return jsonify({"ok": True, "history": session.get("history", [])}), 200


@app.route("/clear-history", methods=["POST"])
def clear_history() -> tuple[Any, int]:
    session["history"] = []
    session.modified = True
    return jsonify({"ok": True, "history": []}), 200


def calculate_arithmetic(data: dict[str, Any]) -> tuple[Any, int]:
    operation = str(data.get("operation", "")).strip().lower()
    a = parse_float(data.get("number_a"), "Angka pertama")

    operation_labels = {
        "add": "Penjumlahan",
        "subtract": "Pengurangan",
        "multiply": "Perkalian",
        "divide": "Pembagian",
        "power": "Pangkat",
        "sqrt": "Akar Kuadrat",
        "modulus": "Modulus",
        "floor_division": "Floor Division",
    }

    if operation not in operation_labels:
        raise ValidationError("Operasi aritmatika tidak dikenali.")

    if operation == "sqrt":
        if a < 0:
            raise ValidationError("Akar kuadrat bilangan negatif tidak dapat dihitung pada bilangan real.")
        result_value = math.sqrt(a)
        result = format_number(result_value)
        formula = f"√{format_number(a)} = {result}"
        steps = [
            f"Ambil angka {format_number(a)}.",
            "Gunakan operasi akar kuadrat.",
            "Pastikan angka tidak negatif karena akar kuadrat real tidak menerima bilangan negatif.",
            formula,
            f"Hasil akhir adalah {result}.",
        ]
    else:
        b = parse_float(data.get("number_b"), "Angka kedua")
        a_text = format_number(a)
        b_text = format_number(b)

        if operation == "add":
            result_value = a + b
            symbol = "+"
            action = "penjumlahan"
        elif operation == "subtract":
            result_value = a - b
            symbol = "-"
            action = "pengurangan"
        elif operation == "multiply":
            result_value = a * b
            symbol = "×"
            action = "perkalian"
        elif operation == "divide":
            if b == 0:
                raise ValidationError("Pembagian dengan nol tidak diperbolehkan.")
            result_value = a / b
            symbol = "÷"
            action = "pembagian"
        elif operation == "power":
            result_value = a**b
            symbol = "^"
            action = "pangkat"
        elif operation == "modulus":
            if b == 0:
                raise ValidationError("Modulus dengan nol tidak diperbolehkan.")
            result_value = a % b
            symbol = "%"
            action = "modulus"
        elif operation == "floor_division":
            if b == 0:
                raise ValidationError("Floor division dengan nol tidak diperbolehkan.")
            result_value = a // b
            symbol = "//"
            action = "floor division"
        else:  # pragma: no cover
            raise ValidationError("Operasi aritmatika tidak dikenali.")

        result = format_number(result_value)
        formula = f"{a_text} {symbol} {b_text} = {result}"
        steps = [
            f"Ambil angka pertama {a_text}.",
            f"Ambil angka kedua {b_text}.",
            f"Gunakan operasi {action}.",
            formula,
            f"Hasil akhir adalah {result}.",
        ]

    return success_response(
        calculator="arithmetic",
        category="Aritmatika",
        title=operation_labels[operation],
        result=result,
        formula=formula,
        steps=steps,
    )


def parse_bool(value: Any, field_name: str) -> bool:
    normalized = str(value).strip().lower()
    if normalized in {"true", "1", "benar", "ya", "yes"}:
        return True
    if normalized in {"false", "0", "salah", "tidak", "no"}:
        return False
    raise ValidationError(f"{field_name} harus bernilai True/False atau 1/0.")


def bool_text(value: bool) -> str:
    return "True" if value else "False"


def calculate_logic(data: dict[str, Any]) -> tuple[Any, int]:
    operation = str(data.get("operation", "")).strip().lower()
    a = parse_bool(data.get("logic_a"), "Input A")

    operation_labels = {
        "and": "AND",
        "or": "OR",
        "not": "NOT",
        "xor": "XOR",
        "nand": "NAND",
        "nor": "NOR",
    }
    if operation not in operation_labels:
        raise ValidationError("Operator logika tidak dikenali.")

    if operation == "not":
        result_value = not a
        result = bool_text(result_value)
        formula = f"NOT {bool_text(a)} = {result}"
        steps = [
            f"Ambil nilai A = {bool_text(a)}.",
            "Operator NOT membalik nilai logika.",
            formula,
            f"Hasil akhir adalah {result}.",
        ]
    else:
        b = parse_bool(data.get("logic_b"), "Input B")
        if operation == "and":
            result_value = a and b
            explanation = "AND bernilai True hanya jika A dan B sama-sama True."
            formula = f"{bool_text(a)} AND {bool_text(b)} = {bool_text(result_value)}"
        elif operation == "or":
            result_value = a or b
            explanation = "OR bernilai True jika minimal salah satu input True."
            formula = f"{bool_text(a)} OR {bool_text(b)} = {bool_text(result_value)}"
        elif operation == "xor":
            result_value = a != b
            explanation = "XOR bernilai True jika A dan B berbeda."
            formula = f"{bool_text(a)} XOR {bool_text(b)} = {bool_text(result_value)}"
        elif operation == "nand":
            result_value = not (a and b)
            explanation = "NAND adalah kebalikan dari AND."
            formula = f"NOT({bool_text(a)} AND {bool_text(b)}) = {bool_text(result_value)}"
        elif operation == "nor":
            result_value = not (a or b)
            explanation = "NOR adalah kebalikan dari OR."
            formula = f"NOT({bool_text(a)} OR {bool_text(b)}) = {bool_text(result_value)}"
        else:  # pragma: no cover
            raise ValidationError("Operator logika tidak dikenali.")

        result = bool_text(result_value)
        steps = [
            f"Ambil nilai A = {bool_text(a)}.",
            f"Ambil nilai B = {bool_text(b)}.",
            explanation,
            formula,
            f"Hasil akhir adalah {result}.",
        ]

    return success_response(
        calculator="logic",
        category="Logika",
        title=operation_labels[operation],
        result=result,
        formula=formula,
        steps=steps,
    )


def int_to_base(value: int, target_base: str) -> str:
    if target_base == "decimal":
        return str(value)

    sign = "-" if value < 0 else ""
    abs_value = abs(value)
    if target_base == "binary":
        return sign + bin(abs_value)[2:]
    if target_base == "octal":
        return sign + oct(abs_value)[2:]
    if target_base == "hexadecimal":
        return sign + hex(abs_value)[2:].upper()
    raise ValidationError("Basis tujuan tidak dikenali.")


def calculate_base(data: dict[str, Any]) -> tuple[Any, int]:
    value_raw = str(data.get("base_value", "")).strip()
    from_base = str(data.get("from_base", "")).strip().lower()
    to_base = str(data.get("to_base", "")).strip().lower()

    if from_base not in BASES:
        raise ValidationError("Basis asal tidak dikenali.")
    if to_base not in BASES:
        raise ValidationError("Basis tujuan tidak dikenali.")
    if value_raw == "":
        raise ValidationError("Input bilangan wajib diisi.")

    try:
        decimal_value = int(value_raw, BASES[from_base])
    except ValueError:
        allowed = {
            "decimal": "0-9",
            "binary": "0 atau 1",
            "octal": "0-7",
            "hexadecimal": "0-9 dan A-F",
        }[from_base]
        raise ValidationError(f"Input '{value_raw}' tidak valid untuk basis {BASE_LABELS[from_base]}. Digit yang diperbolehkan: {allowed}.")

    converted = int_to_base(decimal_value, to_base)
    formula = f"{value_raw} ({BASE_LABELS[from_base]}) = {converted} ({BASE_LABELS[to_base]})"
    steps = [
        f"Baca input {value_raw} sebagai basis {BASE_LABELS[from_base]}.",
        f"Ubah terlebih dahulu ke Decimal: {value_raw} basis {BASES[from_base]} = {decimal_value}.",
        f"Konversi nilai decimal {decimal_value} ke basis {BASE_LABELS[to_base]}.",
        formula,
        f"Hasil akhir adalah {converted}.",
    ]

    return success_response(
        calculator="base",
        category="Basis Bilangan",
        title=f"{BASE_LABELS[from_base]} ke {BASE_LABELS[to_base]}",
        result=converted,
        formula=formula,
        steps=steps,
    )


def temperature_to_celsius(value: float, source: str) -> tuple[float, str]:
    if source == "celsius":
        return value, f"C = {format_number(value)}"
    if source == "fahrenheit":
        return (value - 32) * 5 / 9, f"C = ({format_number(value)} - 32) × 5/9"
    if source == "kelvin":
        return value - 273.15, f"C = {format_number(value)} - 273.15"
    if source == "reamur":
        return value * 5 / 4, f"C = {format_number(value)} × 5/4"
    raise ValidationError("Satuan suhu asal tidak dikenali.")


def celsius_to_temperature(celsius: float, target: str) -> tuple[float, str]:
    if target == "celsius":
        return celsius, f"C = {format_number(celsius)}"
    if target == "fahrenheit":
        return (celsius * 9 / 5) + 32, f"F = ({format_number(celsius)} × 9/5) + 32"
    if target == "kelvin":
        return celsius + 273.15, f"K = {format_number(celsius)} + 273.15"
    if target == "reamur":
        return celsius * 4 / 5, f"R = {format_number(celsius)} × 4/5"
    raise ValidationError("Satuan suhu tujuan tidak dikenali.")


def calculate_temperature(data: dict[str, Any]) -> tuple[Any, int]:
    value = parse_float(data.get("temperature_value"), "Nilai suhu")
    from_unit = str(data.get("from_temperature", "")).strip().lower()
    to_unit = str(data.get("to_temperature", "")).strip().lower()

    labels = {
        "celsius": "Celcius",
        "fahrenheit": "Fahrenheit",
        "kelvin": "Kelvin",
        "reamur": "Reamur",
    }
    if from_unit not in labels:
        raise ValidationError("Satuan suhu asal tidak dikenali.")
    if to_unit not in labels:
        raise ValidationError("Satuan suhu tujuan tidak dikenali.")

    celsius_value, to_c_formula = temperature_to_celsius(value, from_unit)
    if celsius_value < -273.15:
        raise ValidationError("Nilai suhu berada di bawah nol mutlak dan tidak valid secara fisika.")

    result_value, from_c_formula = celsius_to_temperature(celsius_value, to_unit)
    result = format_number(result_value)
    value_text = format_number(value)
    formula = f"{value_text} {labels[from_unit]} = {result} {labels[to_unit]}"
    steps = [
        f"Ambil nilai suhu {value_text} {labels[from_unit]}.",
        f"Konversi ke Celcius menggunakan rumus: {to_c_formula} = {format_number(celsius_value)}.",
        f"Konversi dari Celcius ke {labels[to_unit]} menggunakan rumus: {from_c_formula} = {result}.",
        formula,
        f"Hasil akhir adalah {result} {labels[to_unit]}.",
    ]

    return success_response(
        calculator="temperature",
        category="Suhu",
        title=f"{labels[from_unit]} ke {labels[to_unit]}",
        result=f"{result} {labels[to_unit]}",
        formula=formula,
        steps=steps,
    )


def calculate_currency(data: dict[str, Any]) -> tuple[Any, int]:
    amount = parse_float(data.get("currency_amount"), "Nominal")
    from_currency = str(data.get("from_currency", "")).strip().upper()
    to_currency = str(data.get("to_currency", "")).strip().upper()

    if amount < 0:
        raise ValidationError("Nominal negatif tidak diperbolehkan pada konversi mata uang.")
    if from_currency not in CURRENCY_RATES_TO_IDR:
        raise ValidationError("Mata uang asal tidak dikenali.")
    if to_currency not in CURRENCY_RATES_TO_IDR:
        raise ValidationError("Mata uang tujuan tidak dikenali.")

    amount_in_idr = amount * CURRENCY_RATES_TO_IDR[from_currency]
    result_value = amount_in_idr / CURRENCY_RATES_TO_IDR[to_currency]
    result = format_number(result_value, precision=4)
    amount_text = format_number(amount, precision=4)
    formula = f"{amount_text} {from_currency} = {result} {to_currency}"
    steps = [
        f"Ambil nominal {amount_text} {from_currency}.",
        f"Rate statis: 1 {from_currency} = {format_number(CURRENCY_RATES_TO_IDR[from_currency], precision=4)} IDR.",
        f"Ubah ke IDR: {amount_text} × {format_number(CURRENCY_RATES_TO_IDR[from_currency], precision=4)} = {format_number(amount_in_idr, precision=4)} IDR.",
        f"Rate statis tujuan: 1 {to_currency} = {format_number(CURRENCY_RATES_TO_IDR[to_currency], precision=4)} IDR.",
        f"Konversi ke {to_currency}: {format_number(amount_in_idr, precision=4)} ÷ {format_number(CURRENCY_RATES_TO_IDR[to_currency], precision=4)} = {result}.",
        formula,
    ]

    return success_response(
        calculator="currency",
        category="Mata Uang",
        title=f"{from_currency} ke {to_currency}",
        result=f"{result} {to_currency}",
        formula=formula,
        steps=steps,
    )


def calculate_bonus(data: dict[str, Any]) -> tuple[Any, int]:
    operation = str(data.get("operation", "")).strip().lower()
    labels = {
        "factorial": "Faktorial",
        "fibonacci": "Fibonacci",
    }
    if operation not in labels:
        raise ValidationError("Fitur bonus tidak dikenali.")

    number = parse_non_negative_int(data.get("bonus_number"), "Input bonus", 100)

    if operation == "factorial":
        result_value = math.factorial(number)
        result = str(result_value)
        formula = f"{number}! = {result}"
        steps = [
            f"Ambil bilangan bulat non-negatif n = {number}.",
            "Faktorial berarti mengalikan semua bilangan bulat dari n sampai 1.",
            f"Rumus umum: n! = n × (n-1) × ... × 1.",
            formula,
            f"Hasil akhir adalah {result}.",
        ]
        category = "Faktorial"
    else:
        sequence = []
        a, b = 0, 1
        for _ in range(number + 1):
            sequence.append(a)
            a, b = b, a + b
        result_value = sequence[number]
        result = str(result_value)
        formula = f"F({number}) = {result}"
        preview = ", ".join(map(str, sequence[:15]))
        if len(sequence) > 15:
            preview += ", ..."
        steps = [
            f"Ambil bilangan bulat non-negatif n = {number}.",
            "Deret Fibonacci dimulai dari F(0)=0 dan F(1)=1.",
            "Rumus umum: F(n)=F(n-1)+F(n-2).",
            f"Bangun deret sampai indeks ke-{number}: {preview}.",
            formula,
            f"Hasil akhir adalah {result}.",
        ]
        category = "Fibonacci"

    return success_response(
        calculator="bonus",
        category=category,
        title=labels[operation],
        result=result,
        formula=formula,
        steps=steps,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
