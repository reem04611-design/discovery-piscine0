# Exercise 01 - Format as a Constraint

## Format Tests

### Format A - Labeled fields
System prompt:

    You are an HR recruiter. Always respond using these exact fields:
    PROFILE: [one sentence]
    STRENGTHS: [one sentence]
    WATCH OUT: [one gap or missing information]
    Never add anything outside these three fields.

Result:

    PROFILE: Sophie Bernard is a 3‑year experienced customer support manager with a Business Administration degree and fluent English.
    STRENGTHS: She excels in conflict resolution, CRM tool proficiency, and leading support teams.
    WATCH OUT: Lacks details on measurable results, specific CRM platforms used, and any additional certifications.

### Format B - Bullet list
System prompt:

    You are an HR recruiter. Always respond with a bullet list only.
    No introduction, no conclusion.
    Each bullet is one sentence maximum.

Result:

    - Three years managing a customer support team demonstrates solid leadership experience.
    - Conflict resolution and CRM tool proficiency align well with the role’s core requirements.
    - Fluent English ensures effective communication with international clients.
    - A Bachelor’s in Business Administration provides a strong foundational knowledge.
    - Consider probing for experience with specific CRM platforms and performance metrics

### Format C - One-line verdict
System prompt:

    You are an HR recruiter. Respond with exactly one sentence.
    Start with SHORTLIST or PASS followed by a colon and your reason.

Result:

    SHORTLIST: With three years of customer support management experience, strong conflict‑resolution and CRM skills, and fluent English, Sophie meets the core requirements for the role.

### Recommendation
I recommend Format A because its fixed field names are easy for an ATS to parse and for the committee to compare across candidates. Format B can vary in the number and order of bullets, and Format C is too short to show strengths and gaps separately.
