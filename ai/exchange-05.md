---
id: 5
date: 2026-12-06
tool: ChatGPT
model: Not visible in exported conversation
stage: refactoring
---
## Prompt summary
Minimal maintainability refactoring of the existing controller.
## Exact prompt
Review the attached TSIS portfolio source code. Propose a minimal refactoring that improves maintainability without changing functionality, translations or design. Provide the exact changes, trade-offs and verification tests. Do not introduce dependencies or invent test results.
## Complete response
The complete exported response is transcribed below; original page layout is preserved in ai/review-transcript.pdf. Only the browser print header/footer and private conversation URL are omitted.

```text
TSIS #01 — Source Code Review and Refactoring Proposal

     1. Current architecture assessment
     I reviewed the supplied TSIS_Review_Context.txt , including the portfolio source code, functional requirements, architectural decisions and recorded testing
     evidence.

     The existing architecture is appropriate for a lightweight multilingual portfolio.

     File                                 Responsibility                                                 Recommendation

     src/index.html                       Page structure and accessibility                               Keep unchanged

     src/style.css                        Visual design and responsive layout                            Keep unchanged

     src/content.js                       English, Russian and Kazakh translations                       Keep unchanged

     src/app.js                           Language switching, validation and form behavior               Minor refactoring

     scripts/check_site.py                Existing automated browser checks                              Reuse for verification


     The project already follows separation of concerns and does not require a framework, backend or additional runtime dependencies. Its static architecture
     should be preserved.        TSIS_Review_Context.txt



     Recommendation: Refactor only src/app.js , concentrating on duplicated operations, readability and validation maintainability.


     2. Identified maintainability issues

     ID       Finding                                                                                                    Priority

     R-01     Form status rendering is repeated in several places.                                                       Medium

     R-02     Clearing the form repeats operations already performed by invalidateDraft() .                              Medium

     R-03     Allowed topics and message-length limits are embedded directly in validation logic.                        Low

     R-04     Removal of aria-invalid attributes is duplicated.                                                          Low

     R-05     Event handlers contain multiple operations compressed into single lines.                                   Low


     These are maintainability issues identified through static inspection, not confirmed functional defects.                     TSIS_Review_Context.txt




     3. Proposed exact changes

     R-01 — Centralize status rendering

     Introduce a reusable function:


     function renderStatus() {
          $('formStatus').textContent =
            statusKey ? CONTENT[language][statusKey] : '';
     }


     Use this function in language rendering, form submission, draft invalidation and clearing.

     Benefit: Localized status messages are managed in one place, reducing the risk of inconsistent updates.


     R-02 — Remove redundant clearing operations

     The existing Clear event handler hides and empties the draft after invalidateDraft() has already performed these operations.

     Replace the handler with:


     $('clear').addEventListener('click', () => {
          $('inquiry').reset();
          invalidateDraft();



         statusKey = 'cleared';
         renderStatus();
     });


     Benefit: Removes unnecessary duplication without changing the clearing behavior.


     R-03 — Extract validation constants


     const VALID_TOPICS = ['study', 'project', 'other'];
     const MIN_MESSAGE_LENGTH = 5;
     const MAX_MESSAGE_LENGTH = 500;


     Use these constants in the existing validation conditions.

     Benefit: Validation rules become explicit and easier to locate and maintain.


     R-04 — Centralize validation reset


     function resetValidation() {
         $('topic').removeAttribute('aria-invalid');
         $('message').removeAttribute('aria-invalid');
     }


     Call this function during submission and draft invalidation.

     Benefit: Accessibility-related validation state is reset consistently.


     R-05 — Improve event handler readability

     Extract the language-switching and form-submission logic into named functions and format compressed statements into separate lines.

     Benefit: Individual responsibilities become easier to understand, review and debug.


     4. Complete proposed src/app.js

     The following is the proposed replacement for the existing controller. No other source files need to be modified.



     'use strict';


     const STORAGE_KEY = 'portfolio-language';
     const VALID_TOPICS = ['study', 'project', 'other'];
     const MIN_MESSAGE_LENGTH = 5;
     const MAX_MESSAGE_LENGTH = 500;


     let language = 'en';
     let statusKey = '';


     const $ = (id) => document.getElementById(id);


     try {
         const saved = localStorage.getItem(STORAGE_KEY);
         if (Object.hasOwn(CONTENT, saved)) {
             language = saved;
         }
     } catch {
         /* Storage may be disabled. */
     }


     function renderStatus() {
         $('formStatus').textContent =
             statusKey ? CONTENT[language][statusKey] : '';
     }


     function resetValidation() {
         $('topic').removeAttribute('aria-invalid');
         $('message').removeAttribute('aria-invalid');
     }


     function render() {
         const words = CONTENT[language];



         document.documentElement.lang = language;
         document.title = words.title;
         document.querySelector('meta[name=description]').content =
             words.description;


         document.querySelectorAll('[data-i]').forEach(el => {
             el.textContent = words[el.dataset.i];
         });


         document.querySelectorAll('[data-label]').forEach(el => {
             el.setAttribute('aria-label', words[el.dataset.label]);
         });


         document.querySelectorAll('[data-lang]').forEach(el => {
             el.setAttribute(
                  'aria-pressed',
                  String(el.dataset.lang === language)
             );
         });


         renderStatus();


         if (!$('draft').hidden) {
             showDraft();
         }
     }


     function showDraft() {
         const option = $('topic').selectedOptions[0];


         $('draft').textContent =
             `${option.textContent}\n\n${$('message').value.trim()}`;
     }


     function switchLanguage(event) {
         language = event.currentTarget.dataset.lang;


         try {
             localStorage.setItem(STORAGE_KEY, language);
         } catch {
             /* Optional preference. */
         }


         render();
     }


     function submitInquiry(event) {
         event.preventDefault();


         const topic = $('topic').value;
         const message = $('message').value.trim();


         resetValidation();


         if (!VALID_TOPICS.includes(topic)) {
             statusKey = 'errTopic';
             $('topic').setAttribute('aria-invalid', 'true');
             $('draft').hidden = true;
             $('topic').focus();
         } else if (
             message.length < MIN_MESSAGE_LENGTH ||
             message.length > MAX_MESSAGE_LENGTH
         ) {
             statusKey = 'errMessage';
             $('message').setAttribute('aria-invalid', 'true');
             $('draft').hidden = true;
             $('message').focus();
         } else {
             statusKey = 'success';
             $('draft').hidden = false;
             showDraft();
         }


         renderStatus();
     }




     function invalidateDraft() {
         $('draft').hidden = true;
         $('draft').textContent = '';
         statusKey = '';


         renderStatus();
         resetValidation();
     }


     document.querySelectorAll('[data-lang]').forEach(btn => {
         btn.addEventListener('click', switchLanguage);
     });


     $('inquiry').addEventListener('submit', submitInquiry);
     $('topic').addEventListener('change', invalidateDraft);
     $('message').addEventListener('input', invalidateDraft);


     $('clear').addEventListener('click', () => {
         $('inquiry').reset();
         invalidateDraft();
         statusKey = 'cleared';
         renderStatus();
     });


     render();


     document.querySelector('.skip').addEventListener('click', () => {
         $('main').focus();
     });



     5. Behavior that must remain unchanged


           All English, Russian and Kazakh translations

           All eight required portfolio sections

           Language buttons and required data-testid attributes

           Page title, description and HTML language updates

           Language preference storage and English fallback

           Current page position during language switching

           Message validation between 5 and 500 characters after trimming

           Validation focus and aria-invalid attributes

           Local-only draft preparation and clearing

           Text-only rendering of user input

           Responsive design, colors, typography and layout

           Keyboard navigation and accessibility


     The proposed controller retains textContent instead of innerHTML , preserves storage exception handling and continues to prevent form submission. It
     introduces no new network requests or storage mechanisms.


     6. Trade-offs

     Change                     Advantage                           Trade-off

     Centralized status         Consistent localized feedback       One additional helper function
     rendering

     Simplified Clear handler   Less duplicated code                Relies on invalidateDraft() maintaining its existing
                                                                    responsibility

     Validation constants       Explicit business rules             Maximum length must remain synchronized with HTML
                                                                    maxlength

     Validation reset helper    Consistent accessibility behavior   Additional function indirection

     Named event handlers       Easier debugging and maintenance    More lines of source code

     Single-file refactoring    Small regression risk and simple    Controller remains responsible for multiple related tasks
                                deployment



     The objective is improved readability and reduced duplication, not fewer lines of code or improved execution performance.


     7. Alternatives rejected

     Alternative                                      Decision and reason

     Introduce React or Vue                           Rejected: unnecessary complexity and new dependencies

     Replace textContent with innerHTML               Rejected: introduces an avoidable HTML injection risk

     Rewrite translations                             Rejected: violates the requirement to preserve existing content

     Split the controller into multiple modules       Not recommended at the current project size

     Add backend form submission                      Rejected: changes functionality and privacy guarantees

     Reformat the entire HTML and CSS                 Deferred: increases the diff without being necessary for this refactoring



     8. Verification tests
     The existing evidence reports 19 out of 19 hosted tests passed for commit be50333a2ddc76607dd5eba421cdc527f5cf8ead , dated December 6, 2026. Those
     results describe the existing version, not the proposed refactored version.                TSIS_Review_Context.txt



     The following regression tests should be executed after applying the changes.

     ID      Test procedure                                              Expected result

     RF-     Open the site with no saved preference                      English is displayed
     01

     RF-     Switch between KK, RU and EN                                All translations, metadata and accessible labels update
     02                                                                  correctly

     RF-     Switch language and reload                                  Selected language is restored
     03

     RF-     Set an invalid saved language                               English fallback is used
     04

     RF-     Disable browser storage                                     Language switching continues working
     05

     RF-     Submit without selecting a topic                            Localized topic error appears and focus moves to the topic
     06

     RF-     Submit a valid topic with an empty or whitespace-only       Message validation error appears
     07      message

     RF-     Submit a four-character message                             Message is rejected
     08

     RF-     Submit a five-character message                             Draft is displayed
     09

     RF-     Submit a 500-character message                              Draft is displayed
     10

     RF-     Programmatically submit a 501-character message             Message is rejected
     11

     RF-     Submit a valid message using each allowed topic             Correct localized topic and message appear
     12

     RF-     Switch language while an error is displayed                 Error is translated and validation state is preserved
     13

     RF-     Switch language while a draft is displayed                  Topic and status are translated; user message is
     14                                                                  unchanged

     RF-     Edit the message or change the topic after submission       Previous draft and status disappear
     15

     RF-     Click Clear after preparing a draft or receiving an error   Fields, draft and validation state reset; localized
     16                                                                  confirmation appears

     RF-     Submit <script>alert(1)</script> as text                    Input appears as plain text; no script executes
     17

     RF-     Monitor network and storage during form submission          No message transmission or draft persistence
     18

     RF-     Test keyboard navigation and skip link                      Focus and navigation work correctly
     19




     RF-     Test all languages at a 375 px viewport              No horizontal overflow or design regression
     20

     RF-     Switch languages while viewing an internal section   Current anchor remains unchanged
     21

     RF-     Compare desktop and mobile screenshots before and    No unintended visual differences
     22      after

     RF-     Inspect browser console                              No new JavaScript errors
     23

     RF-     Inspect all section markers and navigation links     All eight sections remain accessible
     24


     Execution status of RF-01–RF-24: Not executed. The table contains proposed test procedures and expected results only.

     For RF-11, programmatic input is necessary because the existing HTML maxlength attribute prevents normal typing beyond 500 characters.


     9. Verification commands
     Use the commands already documented in the project.

     Start the local website:


     python -m http.server 8000 --directory src


     Open:


     http://localhost:8000


     Run the existing automated browser checks in a separate terminal:


     python scripts/check_site.py


     Inspect the changes:


     git diff --check
     git diff --stat
     git diff -- src/app.js
     git status


     Confirm that the other source files remain unchanged:


     git diff HEAD --exit-code -- src/index.html src/style.css src/content.js


     The existing automated test suite should be supplemented with the additional regression cases listed above. No new dependencies are proposed; the existing
     test environment already specifies Playwright and Chromium.


     10. Final review decision

       Proposed refactoring scope

       Source files to modify                                                                New dependencies

       1                                                                                     0
       Planned translation changes                                                           Planned design changes

       0                                                                                     0

       Static source review                                                                                                                            Completed

       Proposed implementation                                                                                                                          Provided

       Regression verification                                                                                                                           Pending



     The proposed refactoring improves maintainability by centralizing repeated operations, making validation rules explicit and separating event-handling
     responsibilities. It preserves the existing static architecture, translations, accessibility mechanisms, privacy guarantees and visual design.



     Limitations: This review is based on the supplied source snapshot and historical testing evidence. The repository and deployed website were not modified. The
     automated test script itself was not included in the reviewed snapshot, and no new browser tests were executed. Functional equivalence is expected from static
     inspection but must be confirmed through regression testing before accepting and releasing the changes.
```
## Output used
Retain the static architecture; use the proposed helpers and boundary tests as a future improvement plan. Reject replacing the entire controller for this release because the existing deployed source is already verified and the replacement was not tested.
## Problems found
Repeated status rendering, redundant clearing, hard-coded validation rules, repeated validation reset, compressed handlers. These are maintainability findings, not confirmed functional failures.
## Changes made
No source changes from this exchange. The proposal remains deferred; RF-01–RF-24 were not executed.
## Verification sources
src/app.js; docs/evidence/hosted/run.json; docs/05_ai_review.md; original transcript pp. 1–7.
Public review conversation: https://chatgpt.com/share/6b1559e9-5c2c-83ed-a4de-488714040a44
