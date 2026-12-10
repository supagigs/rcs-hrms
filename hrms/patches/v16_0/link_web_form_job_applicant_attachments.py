import frappe

from hrms.overrides.job_applicant import link_web_form_attachments


def execute():
	"""Link files uploaded on the job application web form before the fix in after_insert.

	They were left with no attached_to_doctype, so only Administrator could open them.
	"""
	meta = frappe.get_meta("Job Applicant")
	attach_fields = [
		df.fieldname for df in meta.get("fields", {"fieldtype": ("in", ("Attach", "Attach Image"))})
	]
	if not attach_fields:
		return

	applicants = frappe.get_all(
		"Job Applicant",
		or_filters={fieldname: ["like", "/%"] for fieldname in attach_fields},
		pluck="name",
	)
	for name in applicants:
		link_web_form_attachments(frappe.get_doc("Job Applicant", name))
