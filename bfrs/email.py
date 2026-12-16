import logging
from uuid import uuid4

from django.core.mail import send_mail
from wagov_utils.components.utils.email import (
    TemplateEmailBase as WagovTemplateEmailBase,
    email_log,
)

logger = logging.getLogger(__name__)


class TemplateEmailBase(WagovTemplateEmailBase):
    html_template = "bfrs/email/base_email.html"
    txt_template = None

    def send(self, to_addresses, from_address=None, context=None, attachments=None,
             cc=None, bcc=None, headers=None, reply_to=None):
        if not (to_addresses or cc or bcc):
            logger.error("Cannot send email %r without recipients", self.subject)
            return None
        return super().send(
            to_addresses, from_address=from_address, context=context,
            attachments=attachments, cc=cc, bcc=bcc,
            headers={} if headers is None else headers, reply_to=reply_to,
        )


class PlainTextEmail(TemplateEmailBase):
    html_template = None
    txt_template = "bfrs/email/plain_text.txt"


def send_sms_email(message, from_address, to_addresses):
    log_id = uuid4().hex
    email_log("{} Sending SMS to {!r}".format(log_id, to_addresses))
    try:
        sent = send_mail("", message, from_address, to_addresses)
    except Exception as exc:
        email_log("{} Error sending SMS: {!r}".format(log_id, exc))
        raise
    if sent:
        email_log("{} Successfully sent SMS to mail gateway".format(log_id))
    else:
        email_log("{} SMS not sent to mail gateway".format(log_id))
    return sent
