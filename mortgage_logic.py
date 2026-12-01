def calculate_mortgage(amount, down_payment, rate, years):

    if amount <= 0 or rate <= 0 or years <= 0 or down_payment < 0:
        return "Ошибка: все значения должны быть положительными."
    if down_payment >= amount:
        return "Ошибка: первоначальный взнос не может быть больше или равен сумме кредита."

    loan_body = amount - down_payment
    monthly_rate = rate / 100 / 12
    months = years * 12

    # Формула аннуитетного платежа
    annuity_coeff = (monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    monthly_payment = loan_body * annuity_coeff

    total_payment = monthly_payment * months
    total_interest = total_payment - loan_body

    return {
        'loan_body': round(loan_body, 2),
        'monthly_payment': round(monthly_payment, 2),
        'total_payment': round(total_payment, 2),
        'total_interest': round(total_interest, 2)
    }