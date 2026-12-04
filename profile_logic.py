from urllib.parse import urlparse
from decimal import Decimal, InvalidOperation



def validate_common_fields(city, description, cities):
    if not city:
        return "Bitte gib eine Stadt ein."
    if city not in cities:
        return (
            "Die eingegebene Stadt ist nicht in der Liste enthalten. "
            "Bitte wähle eine Stadt aus der Liste aus."
        )
    if description and len(description) > 2000:
        return "Die Beschreibung darf maximal 2000 Zeichen enthalten."

    return None


def validate_company_fields(company_name, industry, website, industries):
    if not company_name:
        return "Bitte gib einen Unternehmensnamen ein."
    if not industry:
        return "Bitte wähle eine Branche aus."
    if industry not in industries:
        return (
            "Die ausgewählte Branche ist nicht gültig. "
            "Bitte wähle eine Branche aus der Liste aus."
        )
    if website is not None:
        try:
            parsed_url = urlparse(website)
            if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
                return "Bitte gib eine gültige Website ein."
        except ValueError:
            return "Bitte gib eine gültige Website ein."

    return None


def validate_freelancer_fields(display_name, job_title, availability, weekly_capacity, hourly_rate, selected_skills, skills):
    error = None

    if not display_name:
        error = "Bitte gib einen Anzeigenamen ein."
    elif not job_title:
        error = "Bitte gib eine Berufsbezeichnung ein."
    elif availability is not None and availability not in ("available", "limited", "unavailable"):
        error = "Bitte wähle eine gültige Verfügbarkeit aus."            
    elif weekly_capacity is not None:
        try:
            weekly_capacity = int(weekly_capacity)
            if not 0 <= weekly_capacity <= 168:
                error = "Die Wochenkapazität muss zwischen 0 und 168 Stunden liegen."
        except ValueError:
            error = "Bitte gib eine gültige Wochenkapazität ein."
    
    hourly_rate_cents = None
    
    if error is None and hourly_rate is not None:
        try:
            rate = Decimal(hourly_rate)

            if not rate.is_finite() or rate < 0:
                error = "Bitte gib einen gültigen Stundensatz ein."
            elif rate > Decimal("10000"):
                error = "Der Stundensatz darf maximal 10.000 € betragen."
            elif rate != rate.quantize(Decimal("0.01")):
                error = "Der Stundensatz darf maximal zwei Nachkommastellen haben."
            else:
                hourly_rate_cents = int(rate * 100)

        except InvalidOperation:
            error = "Bitte gib einen gültigen Stundensatz ein."
    
    if error is None:
        valid_skill_ids = {str(skill["id"]) for skill in skills} # Set der gültigen Skill-IDs
        
        if any(skill_id not in valid_skill_ids for skill_id in selected_skills):
            error = "Bitte wähle ausschließlich gültige Skills aus."
        else:
            unique_skills = []

            for skill_id in selected_skills: # Duplikate entfernen und in Integer umwandeln
                skill_id = int(skill_id)
                if skill_id not in unique_skills:
                    unique_skills.append(skill_id)
            
            selected_skills = unique_skills 

    return error, weekly_capacity, hourly_rate_cents, selected_skills
