# Creating the two evaluation forms

Both versions contain the same six sections, the same questions, the same choices and the
same conditional logic, as described in the specification document.

---

## A. Kobo version — 5 minutes

1. Create a free account on <https://kf.kobotoolbox.org> (or the European server
   <https://eu.kobotoolbox.org>).
2. On the **Projects** home page click **NEW** → **Upload an XLSForm** and upload
   `kobo_app_evaluation_XLSForm.xlsx`.
3. Fill in the name of the project, then click **CREATE PROJECT**.
   At this point the form is only a draft: no link works yet.
4. **Preview the form and test it** before deploying. Check the four conditional rules:
   - choose the role *Other* → the question "Other profession" must appear
   - answer *No* to "first time" → the question "How many times" must appear
   - answer *Yes* to "problems" → the two questions about the problems must appear
   - type 11 in the rating → the form must refuse the value
5. Click **DEPLOY** on the **FORM** page to make the form live.
6. On the same **FORM** page, in the **Collect data** pane, click **COPY** to get the link
   (it looks like `https://ee.kobotoolbox.org/x/AbCdEfGh`), or **OPEN** to test it.
7. **Turn the authentication requirement off** — this step is easy to miss.
   By default a deployed project asks the respondent to sign in with a KoboToolbox account
   before opening the form. Disable that option in the **Collect data** pane, otherwise the
   people who evaluate the application cannot answer.
8. Open the link in a **private browsing window**: this is the only way to see what a person
   without a Kobo account sees.
9. Put the link at the top of `app.py`:

   ```python
   KOBO_FORM_URL = "https://ee.kobotoolbox.org/x/AbCdEfGh"
   ```

If you edit the form later, Kobo shows a yellow banner: the changes stay private until you
click **REDEPLOY**.

The conditional logic is already in the file (`relevant` column): "Other profession" appears
only when the role is *Other*, "How many times" only when the user is not a first-time user,
and the two problem questions only when problems were reported. The satisfaction level is a
`calculate` field followed by a read-only note that displays it.

---

## B. Google Forms version — 5 minutes

1. Open <https://script.google.com> → **New project**.
2. Delete the sample code, paste the whole content of `google_form_apps_script.gs`, save.
3. In the function list choose **createEvaluationForm**, then click **Run**.
4. Google asks for an authorisation the first time: *Review permissions* → your account →
   *Advanced* → *Go to project (unsafe)* → *Allow*. The script only creates a form on your
   own Drive.
5. Open the **execution log**: it prints `EDIT`, `PUBLIC` and `SHORT` links.
6. Put the public (or short) link at the top of `app.py`:

   ```python
   GOOGLE_FORM_URL = "https://forms.gle/XXXXXXXX"
   ```

### Optional — the satisfaction calculation

Google Forms has no calculated field. To reproduce it:

1. In the form, **Responses → Link to Sheets**.
2. Open that spreadsheet → **Extensions → Apps Script**, paste the same file.
3. Run **installSatisfactionTrigger** once.

Every submission then writes `Excellent / Very good / Good / Fair / Poor` next to the answers,
using the same thresholds as the Kobo calculation.

---

## C. Specification → implementation

| Specification | Kobo | Google Forms |
|---|---|---|
| 6 sections | `begin_group` + `style: pages` | one section per page break |
| Date, required | `date` | `addDateItem().setRequired(true)` |
| Name, optional | `text` | `addTextItem()` |
| Role = Other → extra question | `relevant: ${role} = 'other'` | branch to a dedicated section |
| First time = No → number of uses | `relevant: ${first_time} = 'no'` | branch to a dedicated section |
| 5-level agreement scale | `select_one agreement` (likert) | multiple choice, 5 values |
| Features tested | `select_multiple` | checkboxes |
| Problems = Yes → 2 questions | `relevant: ${problems} = 'yes'` | branch to a dedicated section |
| Rating 0–10 | `integer` + `constraint: . >= 0 and . <= 10` | text item + number validation 0–10 |
| Satisfaction level | `calculate` + read-only note | computed on submission by the trigger |
| Multi-line answers | `appearance: multiline` | paragraph items |
| Final thank-you note | `note` | confirmation message |
