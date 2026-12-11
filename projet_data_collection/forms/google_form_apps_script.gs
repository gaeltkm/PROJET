/**
 * Creates the "Web application evaluation" Google Form, identical to the Kobo version:
 * 6 sections, the same questions and choices, the same conditional logic and the same
 * satisfaction calculation.
 *
 * HOW TO USE
 *   1. Go to https://script.google.com  >  New project
 *   2. Delete the sample code, paste this whole file, save (Ctrl+S)
 *   3. Select the function  createEvaluationForm  and click Run
 *   4. Authorise the script when Google asks (your own account, your own form)
 *   5. The execution log prints the EDIT link and the PUBLIC link of the form
 *   6. Paste the public link into config.py  ->  GOOGLE_FORM_URL
 *
 * Conditional logic in Google Forms works through sections: a question that drives a
 * branch must be the LAST question of its own section, which is how the sections below
 * are laid out.
 */

function createEvaluationForm() {
  const form = FormApp.create('Web application evaluation');

  form.setDescription(
    'This form collects users\' feedback on the web application developed as part of the ' +
    'Data Collection exam project. Its purpose is to assess the quality of the interface, ' +
    'the usefulness and reliability of its features (data scraping, download of raw data, ' +
    'data dashboard and access to the forms), any issues encountered, and overall user ' +
    'satisfaction, in order to identify ways to improve the application. ' +
    'Filling in the form takes about 5 to 10 minutes.');

  form.setProgressBar(true);
  form.setCollectEmail(false);
  form.setConfirmationMessage(
    'Thank you for your valuable feedback! Your comments will help us improve the application.');

  const AGREEMENT = ['Strongly disagree', 'Disagree', 'Neutral', 'Agree', 'Strongly agree'];

  // ======================= SECTION 1 - Evaluator information =================
  form.addSectionHeaderItem()
      .setTitle('SECTION 1: Evaluator information');

  form.addDateItem()
      .setTitle('Evaluation date')
      .setRequired(true);

  form.addTextItem()
      .setTitle('Your name (optional)')
      .setRequired(false);

  // last question of the section -> it can drive a branch
  const role = form.addMultipleChoiceItem()
      .setTitle('Your role / profession')
      .setRequired(true);

  // ---- branch target: "Other" only -----------------------------------------
  const pageOther = form.addPageBreakItem().setTitle('Other profession');
  form.addTextItem()
      .setTitle('Other profession')
      .setRequired(true);

  // ---- rest of section 1 ----------------------------------------------------
  const pageAccess = form.addPageBreakItem().setTitle('Access to the application');

  form.addMultipleChoiceItem()
      .setTitle('How did you access the application?')
      .setChoiceValues(['Computer', 'Tablet', 'Smartphone'])
      .setRequired(true);

  const firstTime = form.addMultipleChoiceItem()
      .setTitle('Is this your first time using the application?')
      .setRequired(true);

  // ---- branch target: "No" only ---------------------------------------------
  const pageUsage = form.addPageBreakItem().setTitle('Previous use');
  form.addMultipleChoiceItem()
      .setTitle('How many times have you used it before?')
      .setChoiceValues(['2 to 3 times', '4 to 5 times', 'More than 5 times'])
      .setRequired(false);

  // ======================= SECTION 2 - First impression ======================
  const pageSection2 = form.addPageBreakItem()
      .setTitle('SECTION 2: First impression and interface');

  [
    'The interface is attractive and well designed',
    'The application is easy to navigate',
    'Menus and buttons are clearly labeled',
    'The application loads quickly',
    'The application works well on my device',
  ].forEach(function (title) {
    form.addMultipleChoiceItem()
        .setTitle(title)
        .setChoiceValues(AGREEMENT)
        .setRequired(true);
  });

  // ======================= SECTION 3 - Features ==============================
  form.addPageBreakItem().setTitle('SECTION 3: Features and performance');

  form.addCheckboxItem()
      .setTitle('Which features did you test?')
      .setChoiceValues(['Data collection (scraping)', 'Download',
                        'Filling in the form', 'Data dashboard'])
      .setRequired(true);

  [
    'The features meet my needs',
    'The features are easy to use',
    'The results provided are accurate',
    'The application helps me complete my tasks efficiently',
    'The instructions and help are clear and useful',
  ].forEach(function (title) {
    form.addMultipleChoiceItem()
        .setTitle(title)
        .setChoiceValues(AGREEMENT)
        .setRequired(true);
  });

  // ======================= SECTION 4 - Issues ================================
  form.addPageBreakItem().setTitle('SECTION 4: Issues encountered');

  const problems = form.addMultipleChoiceItem()
      .setTitle('Did you encounter any problems or errors?')
      .setRequired(true);

  // ---- branch target: "Yes" only --------------------------------------------
  const pageProblems = form.addPageBreakItem().setTitle('Details of the problems');

  form.addCheckboxItem()
      .setTitle('What type(s) of problem(s)?')
      .setChoiceValues(['Loading error', 'Display issue', 'Non-working feature',
                        'Data loss', 'Slow performance', 'Confusing interface', 'Other'])
      .setRequired(false);

  form.addParagraphTextItem()
      .setTitle('Please describe the problem(s) in detail')
      .setRequired(false);

  // ======================= SECTION 5 - Overall satisfaction ==================
  const pageSection5 = form.addPageBreakItem()
      .setTitle('SECTION 5: Overall satisfaction');

  const ratingValidation = FormApp.createTextValidation()
      .requireNumberBetween(0, 10)
      .setHelpText('Please give a whole number between 0 and 10.')
      .build();

  form.addTextItem()
      .setTitle('Overall rating of the application')
      .setHelpText('0 = very poor, 10 = excellent')
      .setValidation(ratingValidation)
      .setRequired(true);

  form.addSectionHeaderItem()
      .setTitle('Satisfaction level')
      .setHelpText('Computed from your rating: 9-10 Excellent · 7-8 Very good · ' +
                   '5-6 Good · 3-4 Fair · 0-2 Poor. ' +
                   'The value is calculated automatically when the form is submitted.');

  form.addMultipleChoiceItem()
      .setTitle('Would you recommend this application?')
      .setChoiceValues(['Yes, definitely', 'Yes, probably', 'Maybe', 'Probably not', 'No'])
      .setRequired(true);

  form.addMultipleChoiceItem()
      .setTitle('Would you use this application again?')
      .setChoiceValues(['Yes, regularly', 'Yes, occasionally', 'Maybe', 'Probably not', 'No'])
      .setRequired(true);

  // ======================= SECTION 6 - Suggestions ===========================
  form.addPageBreakItem().setTitle('SECTION 6: Suggestions for improvement');

  form.addParagraphTextItem()
      .setTitle('What are the main strengths of this application?')
      .setRequired(true);

  form.addParagraphTextItem()
      .setTitle('What could be improved?')
      .setRequired(true);

  form.addParagraphTextItem()
      .setTitle('What missing features would you like to see added?')
      .setRequired(false);

  form.addParagraphTextItem()
      .setTitle('Additional comments or suggestions')
      .setRequired(false);

  // ======================= Conditional navigation ============================
  // "Other" jumps to the extra question, every other role skips it.
  role.setChoices([
    role.createChoice('Student', pageAccess),
    role.createChoice('Teacher', pageAccess),
    role.createChoice('Researcher', pageAccess),
    role.createChoice('Data analyst', pageAccess),
    role.createChoice('Developer', pageAccess),
    role.createChoice('Project manager', pageAccess),
    role.createChoice('Other', pageOther),
  ]);
  pageOther.setGoToPage(pageAccess);

  // "No" asks how many times, "Yes" goes straight to section 2.
  firstTime.setChoices([
    firstTime.createChoice('Yes', pageSection2),
    firstTime.createChoice('No', pageUsage),
  ]);
  pageUsage.setGoToPage(pageSection2);

  // "Yes" asks for the details of the problems, "No" skips them.
  problems.setChoices([
    problems.createChoice('Yes', pageProblems),
    problems.createChoice('No', pageSection5),
  ]);
  pageProblems.setGoToPage(pageSection5);

  Logger.log('EDIT   : %s', form.getEditUrl());
  Logger.log('PUBLIC : %s', form.getPublishedUrl());
  Logger.log('SHORT  : %s', form.shortenFormUrl(form.getPublishedUrl()));
  return form;
}


/**
 * Satisfaction level - the same rule as the Kobo calculation:
 * if(rating >= 9, "Excellent", if(rating >= 7, "Very good",
 *   if(rating >= 5, "Good", if(rating >= 3, "Fair", "Poor"))))
 */
function satisfactionLevel_(rating) {
  const value = Number(rating);
  if (isNaN(value)) return '';
  if (value >= 9) return 'Excellent';
  if (value >= 7) return 'Very good';
  if (value >= 5) return 'Good';
  if (value >= 3) return 'Fair';
  return 'Poor';
}


/**
 * Google Forms has no calculated field, so the level is computed on submission and
 * written next to the answers in the linked response spreadsheet.
 *
 * To activate it: link the form to a spreadsheet (Responses > Link to Sheets), then run
 * installSatisfactionTrigger once.
 */
function onFormSubmitComputeSatisfaction(event) {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  const headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];

  let ratingColumn = -1;
  for (let i = 0; i < headers.length; i++) {
    if (String(headers[i]).indexOf('Overall rating') === 0) ratingColumn = i + 1;
  }
  if (ratingColumn === -1) return;

  let levelColumn = headers.indexOf('Satisfaction level') + 1;
  if (levelColumn === 0) {
    levelColumn = sheet.getLastColumn() + 1;
    sheet.getRange(1, levelColumn).setValue('Satisfaction level');
  }

  const row = event.range ? event.range.getRow() : sheet.getLastRow();
  const rating = sheet.getRange(row, ratingColumn).getValue();
  sheet.getRange(row, levelColumn).setValue(satisfactionLevel_(rating));
}


/** Run this once, from the spreadsheet linked to the form. */
function installSatisfactionTrigger() {
  const spreadsheet = SpreadsheetApp.getActiveSpreadsheet();
  ScriptApp.newTrigger('onFormSubmitComputeSatisfaction')
      .forSpreadsheet(spreadsheet)
      .onFormSubmit()
      .create();
  Logger.log('Trigger installed on %s', spreadsheet.getName());
}
