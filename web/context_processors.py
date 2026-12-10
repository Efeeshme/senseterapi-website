from . import content


def site_contact(request):
    return {"site_contact": {"whatsapp_number": content.WHATSAPP_NUMBER}}
