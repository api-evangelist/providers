---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 0
  name: Vaquill AI Agentic Access
  operation_count: 185
  slug: vaquill-ai-agentic-access
  summary_line: 185 operations · 82 acting
api_count: 3
apis:
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Law-change alerts. Subscribe to a **board** (a tracked corpus source, identified by `corpusType` plus an optional `state`) and get a webhook or email whenever it refreshes with real changes, naming th
  name: Vaquill AI Board Watches API
  phrasing_intents:
  - id: list_boards_api_v1_boards_get
    intent: List the boards I can watch
    question: Which state and federal statutes are available to watch?
  - id: list_watches_api_v1_watches_get
    intent: List my board watches
    question: What board watches do I currently have set up?
  - id: create_watch_api_v1_watches_post
    intent: Watch a board for changes
    question: How do I get notified when a state statute is amended?
  - id: test_watch_api_v1_watches__watch_id__test_post
    intent: Send a test delivery for a watch
    question: How can I check that my webhook endpoint receives board change notifications?
  - id: update_watch_api_v1_watches__watch_id__patch
    intent: Pause, resume or rotate a board watch
    question: Can I pause a board watch without deleting it?
  - id: delete_watch_api_v1_watches__watch_id__delete
    intent: Delete a board watch
    question: How do I permanently stop a board watch?
  - id: list_watch_changes_api_v1_watches__watch_id__changes_get
    intent: List changes on a watched board
    question: What sections were added, amended or removed on the board I'm watching?
  - id: get_watch_change_diff_api_v1_watches__watch_id__changes__change_id__diff_get
    intent: Get before-and-after text for one change
    question: What exactly changed in a section the watch caught?
  phrasing_ops: 9
  slug: vaquill-ai-board-watches-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The dated events across a matter's documents, as one timeline, with duplicate and date-conflict flags.
  name: Vaquill AI Chronology API
  phrasing_intents:
  - id: chronologyEvents.list
    intent: List a matter's chronology events
    question: What events have been recorded in a matter's timeline?
  - id: chronologyEvents.create
    intent: Add an event to the chronology
    question: How do I add a hand-entered event to a matter's timeline?
  - id: chronologyEvents.update
    intent: Correct a chronology event
    question: Can I fix the date on an event that was entered wrong?
  - id: chronologyEvents.delete
    intent: Delete a chronology event
    question: How do I remove an event from the timeline?
  - id: chronology.extractionStatus
    intent: Check how far extraction has gone
    question: Are the extracted events on my matter's timeline yet?
  - id: chronology.export
    intent: Export the chronology as CSV, PDF or DOCX
    question: How do I download the matter's timeline as a PDF?
  phrasing_ops: 6
  slug: vaquill-ai-chronology-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The people and companies matters are filed under. Synchronous CRUD.
  name: Vaquill AI Clients API
  phrasing_intents:
  - id: clients.list
    intent: List clients in the organization
    question: Which clients are in my organization?
  - id: clients.create
    intent: Create a client
    question: How do I add a new client to the organization?
  - id: clients.get
    intent: Get a client
    question: What details are stored for one client?
  - id: clients.update
    intent: Update a client
    question: How do I change a client's phone number?
  - id: clients.delete
    intent: Delete a client
    question: How do I remove a client from the organization?
  - id: clients.matters
    intent: List a client's matters
    question: What matters belong to a client?
  phrasing_ops: 6
  slug: vaquill-ai-clients-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Diffing two documents in a matter into structural changes, with a substantive-versus-cosmetic judgment and a downloadable redline.
  name: Vaquill AI Comparisons API
  phrasing_intents:
  - id: comparisons.create
    intent: Compare two documents in a matter
    question: How do I compare a revised contract against the original in a matter?
  - id: comparisons.list
    intent: List comparisons in a matter
    question: Which document comparisons have been run in a matter?
  - id: comparisons.get
    intent: Get a document comparison
    question: What is the status and summary of a document comparison?
  - id: comparisons.delete
    intent: Delete a document comparison
    question: How do I delete a document comparison so it can be restored later?
  - id: comparisons.hunks
    intent: List the changes in a comparison
    question: What changes were made between the original and revised documents?
  - id: comparisons.export
    intent: Export a comparison as a redline
    question: How do I get a shareable link to a comparison's redline?
  phrasing_ops: 6
  slug: vaquill-ai-comparisons-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Checking one document against one regulation''s requirement checklist: a verdict per requirement with the article it comes from, the gaps, and what to do about them. Only regulations with a real checkl'
  name: Vaquill AI Compliance API
  phrasing_intents:
  - id: complianceChecks.create
    intent: Check a document against a regulation
    question: How do I check a contract against a regulation like GDPR or HIPAA?
  - id: complianceChecks.get
    intent: Get a compliance check's findings
    question: What did a compliance check find in my document?
  - id: complianceChecks.export
    intent: Export a compliance check as a report
    question: Can I export a compliance check as a PDF or Word document?
  phrasing_ops: 3
  slug: vaquill-ai-compliance-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Your own credit balance: what is spendable right now, where it came from, and what is about to expire. Free and never charged, so it is safe to poll for low-balance alerting or to pre-flight a batch j'
  name: Vaquill AI Credits API
  phrasing_intents:
  - id: get_credit_balance_api_v1_credits_balance_get
    intent: Check how many credits remain
    question: How many credits does my API key have left?
  phrasing_ops: 1
  slug: vaquill-ai-credits-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Files in a matter: their metadata, their ingested text, and the original bytes. A document is only usable by retrieval, drafting and review once its status is `succeeded`.'
  name: Vaquill AI Documents API
  phrasing_intents:
  - id: documents.list
    intent: List documents in a matter
    question: Which documents are in a matter?
  - id: documents.get
    intent: Get a document's metadata
    question: What is the status of a document?
  - id: documents.delete
    intent: Delete a document from a matter
    question: How do I remove a document from a matter?
  - id: documents.update
    intent: Move a document between folders
    question: How do I file a document into a folder?
  - id: documents.text
    intent: Get a document's extracted text
    question: What text does drafting read for a document?
  - id: documents.download
    intent: Download a document's original file
    question: How do I download the original uploaded file?
  - id: documents.summary
    intent: Get a document's summary
    question: What summary has been generated for a document?
  phrasing_ops: 7
  slug: vaquill-ai-documents-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Generating, revising and exporting draft documents. Bodies come out as sections and go in as markdown; the editor's own format is never on the wire. Rendered files come from the export route.
  name: Vaquill AI Drafting API
  phrasing_intents:
  - id: draftCategories.list
    intent: List drafting categories
    question: What document types can I generate drafts for?
  - id: drafts.list
    intent: List drafts in a matter
    question: Which drafts exist in a matter?
  - id: drafts.generate
    intent: Generate a draft
    question: How do I generate a contract draft in a matter?
  - id: drafts.createFromDocument
    intent: Convert an uploaded document to a draft
    question: How do I turn an uploaded contract into an editable draft?
  - id: drafts.get
    intent: Get a draft's sections
    question: How do I read the sections of a draft?
  - id: drafts.update
    intent: Replace a draft's body
    question: How do I replace the whole body of a draft?
  - id: drafts.delete
    intent: Move a draft to the trash
    question: How do I trash a draft so it is no longer listed?
  - id: drafts.improve
    intent: Revise a draft into a new one
    question: How do I get a revised version of a draft without overwriting the original?
  phrasing_ops: 22
  slug: vaquill-ai-drafting-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'The cross-document fact ledger for a matter: what every document in it asserts, coalesced and cited back to its source passages.'
  name: Vaquill AI Facts API
  phrasing_intents:
  - id: factSets.list
    intent: List fact sets in a matter
    question: What fact sets have been generated for a matter?
  - id: factSets.generate
    intent: Generate a fact ledger for a matter
    question: How do I build a fact ledger from a matter's documents?
  - id: factSets.get
    intent: Get a fact set's status and coverage
    question: Is a fact set current or stale?
  - id: factSets.facts
    intent: List the facts in a fact set
    question: What facts are in a fact set?
  - id: factSets.export
    intent: Export a fact set as CSV, PDF or DOCX
    question: How do I export a fact set as a document?
  phrasing_ops: 5
  slug: vaquill-ai-facts-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Organization inside and across matters. The same folders the web app shows, so one created here appears in the customer's browser.
  name: Vaquill AI Folders API
  phrasing_intents:
  - id: folders.list
    intent: List folders in the organization
    question: Which folders exist across my whole organization?
  - id: folders.create
    intent: Create a folder
    question: How do I create a new folder in my organization?
  - id: folders.get
    intent: Get a folder
    question: What are the details of one folder?
  - id: folders.update
    intent: Rename or move a folder
    question: How do I rename a folder?
  - id: folders.delete
    intent: Delete a folder
    question: How do I delete a folder?
  phrasing_ops: 5
  slug: vaquill-ai-folders-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The India Credits API from Vaquill AI — 1 operation(s) for india credits.
  name: Vaquill AI India Credits API
  phrasing_intents:
  - id: get_india_credit_balance_api_v1_in_credits_balance_get
    intent: Check my India API credit balance
    question: How many India API credits does my account have left?
  phrasing_ops: 1
  slug: vaquill-ai-india-credits-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: The India Pricing API from Vaquill AI — 1 operation(s) for india pricing.
  name: Vaquill AI India Pricing API
  phrasing_intents:
  - id: get_pricing_in_api_v1_in_api_credits_pricing_get
    intent: Get India API credit pricing
    question: How much does each India legislation API call cost in credits?
  phrasing_ops: 1
  slug: vaquill-ai-india-pricing-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The Indian Acts and Legislation API from Vaquill AI — 17 operation(s) for indian acts and legislation.
  name: Vaquill AI Indian Acts and Legislation API
  phrasing_intents:
  - id: search_acts_api_v1_in_acts_search_post
    intent: Search Indian acts and regulations
    question: How do I find a provision in an Indian law by keyword?
  - id: list_act_filters_api_v1_in_acts_filters_get
    intent: List valid filter values for legislation search
    question: What values can I use for the state or department filter in legislation searches?
  - id: get_act_text_api_v1_in_acts__act_id__text_get
    intent: Get URLs for an act's text
    question: Where can I download the full text of an Indian act as a PDF or HTML?
  - id: get_act_amendments_api_v1_in_acts__act_id__amendments_get
    intent: Get an act's amendment history
    question: What amendments have been made to an Indian act over time?
  - id: list_acts_api_v1_in_acts_list_get
    intent: Browse Indian acts
    question: Which Indian acts were enacted in a given year range?
  - id: get_corresponding_provisions_api_v1_in_acts_corresponding_provisions__act_code__get
    intent: Map a repealed code to its replacement
    question: Which sections of the 2023 Bharatiya Nyaya Sanhita replace the old Indian Penal Code?
  - id: get_coverage_api_v1_in_acts_coverage_get
    intent: Describe the Indian legislation corpus
    question: How many Indian acts and provisions does the corpus hold?
  - id: resolve_india_citation
    intent: Resolve a legal citation to a provision
    question: How do I turn a citation like u/s 302 IPC into the provision it names?
  phrasing_ops: 18
  slug: vaquill-ai-indian-acts-and-legislation-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Spreadsheet-style extraction across many documents: rows are documents, columns are questions, cells are answers with verified citations. Building a grid is free; running it is what costs.'
  name: Vaquill AI Matrices API
  phrasing_intents:
  - id: matrices.create
    intent: Create a matrix for a matter
    question: How do I build a grid of questions over documents in a matter?
  - id: matrices.list
    intent: List the matrices filed to a matter
    question: Which matrices have been filed to a matter?
  - id: matrices.get
    intent: Get a matrix's header and rows
    question: What questions and documents does a matrix have?
  - id: matrices.delete
    intent: Delete a matrix and its answers
    question: How do I delete a matrix and everything in it?
  - id: matrices.update
    intent: Rename or redescribe a matrix
    question: Can I rename a matrix or change its description?
  - id: matrices.run
    intent: Run a matrix to extract answers
    question: How do I extract answers from every unanswered cell in a matrix?
  - id: matrices.cells
    intent: List a matrix's answers with citations
    question: Which cells in a matrix have answers with verified citations?
  - id: matrices.export
    intent: Export a matrix as CSV or XLSX
    question: How do I download a matrix as a spreadsheet?
  phrasing_ops: 16
  slug: vaquill-ai-matrices-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: A citation-backed summary of everything filed to a matter, generated on demand and readable claim by claim.
  name: Vaquill AI Matter summary API
  phrasing_intents:
  - id: summaries.list
    intent: List a matter's generated summaries
    question: What summaries have been generated for this matter?
  - id: summaries.generate
    intent: Generate a matter summary
    question: How do I generate a summary of a matter?
  - id: summaries.get
    intent: Get a matter summary with its sections
    question: How do I read one matter summary section by section?
  - id: summaries.export
    intent: Export a matter summary as PDF or DOCX
    question: How do I export a matter summary as a PDF?
  phrasing_ops: 4
  slug: vaquill-ai-matter-summary-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The unit of work everything else hangs off. A matter scopes documents, drafts, reviews, comparisons and matrices, and it is what a credential's access is checked against.
  name: Vaquill AI Matters API
  phrasing_intents:
  - id: matters.list
    intent: List matters in the organization
    question: Which matters exist in my organization?
  - id: matters.create
    intent: Create a matter
    question: How do I create a new matter for a client?
  - id: matters.default
    intent: Get the default matter
    question: What is the default matter that unfiled work lands in?
  - id: matters.get
    intent: Get a matter
    question: How do I look up one matter by id?
  - id: matters.update
    intent: Update a matter
    question: How do I change the responsible attorney on a matter?
  - id: matters.delete
    intent: Delete an empty matter
    question: How do I delete a matter that still holds documents?
  phrasing_ops: 6
  slug: vaquill-ai-matters-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Screening one inbound NDA against ten standard criteria and, where you name one, your own NDA playbook. Answers `green`, `yellow` or `red` with the reasoning per criterion, plus a report you can forwa
  name: Vaquill AI NDA triage API
  phrasing_intents:
  - id: ndaTriages.create
    intent: Screen an NDA against criteria and a playbook
    question: How do I screen an inbound NDA against ten criteria?
  - id: ndaTriages.get
    intent: Get an NDA triage
    question: Has my NDA triage finished screening?
  - id: ndaTriages.export
    intent: Export an NDA triage as a report
    question: Can I get an NDA triage as a PDF or DOCX report?
  phrasing_ops: 3
  slug: vaquill-ai-nda-triage-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'The one job envelope. Every long-running call answers `202` with an operation, and polling this resource is the only way to learn it finished: there are no webhooks. Five statuses, no synonyms.'
  name: Vaquill AI Operations API
  phrasing_intents:
  - id: operations.get
    intent: Check a long-running operation
    question: Has my long-running operation finished?
  - id: operations.list
    intent: List long-running operations
    question: Which long-running operations are still running?
  phrasing_ops: 2
  slug: vaquill-ai-operations-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: The organization's negotiating positions, per contract type, and the starter templates to build them from. A playbook is the input a contract review is measured against.
  name: Vaquill AI Playbooks API
  phrasing_intents:
  - id: playbooks.list
    intent: List the organization's playbooks
    question: Which negotiation playbooks does my organization own?
  - id: playbooks.create
    intent: Author a playbook from positions
    question: How do I create a playbook from my own negotiating positions?
  - id: playbooks.fromTemplate
    intent: Create a playbook from a starter template
    question: How do I turn one of the starter templates into a playbook I can edit?
  - id: playbooks.get
    intent: Get a playbook with all its positions
    question: What positions does a particular playbook hold?
  - id: playbooks.update
    intent: Replace a playbook's name and positions
    question: How do I rename a playbook or change its positions?
  - id: playbookTemplates.list
    intent: List starter playbook templates
    question: What starter templates are available to my organization?
  - id: playbookExtractions.create
    intent: Extract positions from a contract
    question: How do I read the positions out of a signed contract?
  - id: playbookExtractions.get
    intent: Get the positions an extraction found
    question: What positions did the extraction find in my contract?
  phrasing_ops: 8
  slug: vaquill-ai-playbooks-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Credit pricing and conversion rates. No authentication required. 1 credit = $0.01 USD.
  name: Vaquill AI Pricing API
  phrasing_intents:
  - id: get_pricing_api_v1_api_credits_pricing_get
    intent: Get the API credit pricing matrix
    question: How many API credits does each legal text lookup cost?
  phrasing_ops: 1
  slug: vaquill-ai-pricing-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Asking legal questions and getting grounded, cited answers. This API does NOT stream: an ask answers `202` and you poll the operation, then read the answer off the message it points at. Conversation s'
  name: Vaquill AI Research API
  phrasing_intents:
  - id: chats.list
    intent: List the conversations in a matter
    question: What conversations have been opened in a matter?
  - id: chats.create
    intent: Open a conversation in a matter
    question: How do I start a new chat in a matter?
  - id: chats.get
    intent: Get a conversation's title and activity
    question: What title does a particular chat have?
  - id: chats.update
    intent: Rename a conversation
    question: Can I rename an existing chat?
  - id: chats.delete
    intent: Delete a conversation and its derived data
    question: How do I delete a chat and everything built from it?
  - id: research.ask
    intent: Ask a question in a chat
    question: How do I ask a legal question in a chat?
  - id: messages.list
    intent: List the turns in a conversation
    question: What did each turn in a chat say?
  - id: messages.get
    intent: Get one turn and its citations
    question: What did a specific turn in a chat say, and which sources did it cite?
  phrasing_ops: 17
  slug: vaquill-ai-research-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'Reviewing one contract against a playbook: clause analysis, redlines, flags, liability exposure and a reported sign-off gate. Export applies the redlines as native Word tracked changes.'
  name: Vaquill AI Reviews API
  phrasing_intents:
  - id: reviews.create
    intent: Queue a contract review against a playbook
    question: How do I get a contract reviewed against a playbook?
  - id: reviews.list
    intent: List contract reviews in a matter
    question: What contract reviews have been run in this matter?
  - id: reviews.get
    intent: Get a contract review's findings
    question: What findings did a contract review produce?
  - id: reviews.delete
    intent: Delete a contract review
    question: Can I delete a contract review I no longer need?
  - id: reviews.export
    intent: Export a reviewed contract with redlines
    question: How do I get a redlined version of a reviewed contract?
  phrasing_ops: 5
  slug: vaquill-ai-reviews-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Getting files in. One presigned multipart flow at every size, with the bytes going straight to storage and never through this API. Initiate, PUT each part, then complete.
  name: Vaquill AI Uploads API
  phrasing_intents:
  - id: uploads.initiate
    intent: Start a file upload session
    question: How do I start uploading a document into a matter?
  - id: uploads.list
    intent: List file upload sessions
    question: Which file uploads are still in progress in my organization?
  - id: uploads.presignPart
    intent: Re-sign one upload part
    question: How do I get fresh URLs for parts of an upload that timed out?
  - id: uploads.complete
    intent: Finish an upload and start ingesting
    question: How do I finish a file upload and kick off ingestion?
  - id: uploads.formats
    intent: List supported upload formats
    question: Which file types and part sizes does the upload API accept?
  - id: uploads.abort
    intent: Abort an upload
    question: How do I cancel an upload that is still in progress?
  phrasing_ops: 6
  slug: vaquill-ai-uploads-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: 'State session laws: the acts of each legislature as they were enacted, chapter by chapter, before they are folded into a code. A session law is what the governor signs. It carries the act''s own text, '
  name: Vaquill AI US Session Laws API
  phrasing_intents:
  - id: get_session_law_changes_api_v1_us_session_laws_changes_get
    intent: Sync the session law registry feed
    question: How do I keep a local copy of the state session law registry up to date?
  - id: get_session_laws_batch_api_v1_us_session_laws_batch_post
    intent: Fetch many session laws by id or citation
    question: Can I read up to 50 state session laws in one call by their ids or citations?
  - id: search_session_laws_api_v1_us_session_laws_search_post
    intent: Search the text of state session laws
    question: How do I find state session laws by what they say, like a bill number or a quoted phrase?
  - id: list_session_laws_api_v1_us_session_laws_list_get
    intent: List a state's session laws
    question: Which session laws did a state legislature pass in a given session?
  - id: get_session_law_body_api_v1_us_session_laws__session_law_id__body_get
    intent: Read the printed text of a state session law
    question: What does a state act actually say, word for word as it was printed?
  - id: get_session_law_api_v1_us_session_laws__session_law_id__get
    intent: Get a session law's record without its text
    question: What is the citation, session and approval date of a state session law?
  phrasing_ops: 6
  slug: vaquill-ai-us-session-laws-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Search and retrieve US primary law. Covers the United States Code and the Statutes at Large, the Code of Federal Regulations and its annual editions, state statutory codes and administrative regulatio
  name: Vaquill AI US Statutes API
  phrasing_intents:
  - id: search_statutes_api_v1_us_statutes_search_post
    intent: Search US statutes, constitutions and executive actions
    question: How do I find the provision that lets a state ban a drug?
  - id: get_section_api_v1_us_statutes_section__act_id__get
    intent: Get metadata for a statute section
    question: What is the title, citation and source links for a statute section?
  - id: resolve_statute_citation
    intent: Resolve a Bluebook citation to a section
    question: Does a Bluebook citation like 42 U.S.C. 1983 resolve to a real statute section?
  - id: resolve_statute_citations_batch
    intent: Resolve many citations at once
    question: Can I verify dozens of citations in a brief with one call?
  - id: get_section_neighbors_api_v1_us_statutes_section__act_id__related_get
    intent: Get the sections before and after a section
    question: What section comes immediately before and after a given statute section?
  - id: get_sections_batch_api_v1_us_statutes_sections_post
    intent: Get metadata for many sections
    question: Can I fetch metadata for up to 50 statute sections in one call?
  - id: get_section_body_api_v1_us_statutes_section__act_id__body_get
    intent: Get the full text of a statute section
    question: What does a statute section actually say, in plain text?
  - id: count_statute_sections_api_v1_us_statutes_count_post
    intent: Count statute sections in a scope
    question: How many sections are in a title or chapter of the U.S. Code?
  phrasing_ops: 15
  slug: vaquill-ai-us-statutes-api
- baseURL: https://api.vaquill.ai/api/v1
  baseurl_source: declared
  description: Multi-step analyses from a fixed catalogue. Read a definition to learn what documents and inputs it takes, launch a run inside a matter, then download the artifacts it produces.
  name: Vaquill AI Workflows API
  phrasing_intents:
  - id: workflows.list
    intent: List the workflows available to run
    question: Which workflow definitions can I run inside a matter?
  - id: workflows.run
    intent: Run a workflow inside a matter
    question: How do I launch a workflow inside a matter?
  - id: workflowRuns.get
    intent: Get a workflow run
    question: What progress has a workflow run made?
  - id: workflowRuns.delete
    intent: Delete a workflow run
    question: Can I delete a workflow run and its event history?
  - id: workflowRuns.artifact
    intent: Download a workflow run's artifact
    question: How do I download one deliverable a workflow run produced?
  - id: workflowRuns.list
    intent: List workflow runs in a matter
    question: Which workflow runs have been launched in a matter?
  phrasing_ops: 6
  slug: vaquill-ai-workflows-api
artifact_total: 120
asyncapis:
- description: ''
  name: Vaquill Ai Webhooks
  slug: vaquill-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vaquill-ai/capabilities/vaquill-ai-capability-edges.yml
  title: Vaquill AI Business Capability Map
  type: CapabilityMap
  url: capabilities/vaquill-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/vaquill-ai/finops/vaquill-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/vaquill-ai-finops.yml
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/well-known/vaquill-ai-vaquill-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vaquill-ai-vaquill-security.txt
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/well-known/vaquill-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vaquill-ai-security.txt
- group: build
  href: https://artifacts.apis.io/vaquill-ai/integrations/vaquill-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vaquill-ai-integration-edges.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vaquill.ai/
- group: design
  href: https://artifacts.apis.io/vaquill-ai/asyncapi/vaquill-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vaquill-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/agentic-access/vaquill-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vaquill-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vaquill-ai/rate-limits/vaquill-ai-workspace-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vaquill-ai-workspace-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/vaquill-ai/rate-limits/vaquill-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vaquill-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vaquill-ai/plans/vaquill-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vaquill-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/rules/vaquill-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vaquill-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/json-ld/vaquill-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vaquill-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vaquill-ai/vocabulary/vaquill-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vaquill-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/data-model/vaquill-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vaquill-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vaquill-ai/changelog/vaquill-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vaquill-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/conventions/vaquill-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vaquill-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/conventions/vaquill-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vaquill-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/vaquill-ai/sandbox/vaquill-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vaquill-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/authentication/vaquill-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vaquill-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/scopes/vaquill-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vaquill-ai-scopes.yml
- group: operate
  href: https://artifacts.apis.io/vaquill-ai/lifecycle/vaquill-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/vaquill-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/lifecycle/vaquill-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vaquill-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/errors/vaquill-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaquill-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/errors/vaquill-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vaquill-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vaquill-ai/conformance/vaquill-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaquill-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaquill-ai/overlays/vaquill-ai-india-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vaquill-ai-india-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/llms/vaquill-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaquill-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/llms/vaquill-ai-docs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vaquill-ai-docs-llms.txt
- group: build
  href: https://artifacts.apis.io/vaquill-ai/mcp/vaquill-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vaquill-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/mcp/vaquill-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vaquill-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vaquill-ai/well-known/vaquill-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vaquill-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vaquill-ai/hosts/vaquill-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vaquill-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vaquill-ai/vendors/vaquill-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vaquill-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/vaquill-ai/packages/vaquill-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/vaquill-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/vaquill-ai/packages/vaquill-ai-packages.yml
  title: ''
  type: Packages
  url: packages/vaquill-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.vaquill.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.vaquill.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.vaquill.ai/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://www.vaquill.ai/docs/api-reference/us-statutes/search-us-statutes-constitutions-court-rules-and-executive-actions
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vaquill.ai/docs/api-guide/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vaquill.ai/docs/api-guide/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vaquill.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.vaquill.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vaquill-AI
- group: operate
  title: ''
  type: Support
  url: https://www.vaquill.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://app.vaquill.ai/auth/signup
- group: start
  title: ''
  type: Login
  url: https://app.vaquill.ai/auth/login
- group: start
  title: ''
  type: Sandbox
  url: https://www.vaquill.ai/playground
- group: auth
  title: ''
  type: Security
  url: https://www.vaquill.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vaquill.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vaquill.ai/privacy
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/security/vaquill-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vaquill-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/security/vaquill-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vaquill-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vaquill-ai/security/vaquill-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaquill-ai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vaquill-ai/terms/vaquill-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vaquill-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vaquill-ai/privacy/vaquill-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vaquill-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vaquill-ai/eligibility/vaquill-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vaquill-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vaquill-ai/ai-preferences/vaquill-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vaquill-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vaquill-ai/data-license/vaquill-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vaquill-ai-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vaquill-ai/vaquill-antigravity-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vaquill-ai/vaquill-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/vaquill-ai/vaquill-mcp
created: '2026-10-07'
description: 'Vaquill AI is US primary law data infrastructure: a credit-metered Legal Data API over the US Code, the CFR, every state and territory statutory code, regulations, constitutions, court rules, session laws, agency guidance and executive orders (5M+ sections, 54 jurisdictions), a sibling India API over central and state legislation, a Legal Workspace API for driving matters, documents, drafting, review and compliance checks from your own backend, and a hosted MCP server (OAuth or API key) with a local uvx package and a Claude Code plugin. Three OpenAPI 3.1 documents are published on api.vaquill.ai, and the Open US Law corpus is released on GitHub under CC BY-NC 4.0.'
finops:
- has_sources: true
  method: derived
  name: Vaquill AI Finops
  primary_unit: ''
  service_category: ''
  slug: vaquill-ai-finops
  template: true
image: https://www.vaquill.ai/opengraph-image?e9fbcdc281d37e49
json_schemas:
- name: ActCitedByResponse
  property_count: 15
  slug: vaquill-ai-act-cited-by-response
- name: ActSearchRequest
  property_count: 17
  slug: vaquill-ai-act-search-request
- name: ActStatusResponse
  property_count: 26
  slug: vaquill-ai-act-status-response
- name: ActSubordinateResponse
  property_count: 15
  slug: vaquill-ai-act-subordinate-response
- name: ActTextResponse
  property_count: 13
  slug: vaquill-ai-act-text-response
- name: ApiCreditPricingResponse
  property_count: 4
  slug: vaquill-ai-api-credit-pricing-response
- name: AskRequest
  property_count: 15
  slug: vaquill-ai-ask-request
- name: CellVerification
  property_count: 4
  slug: vaquill-ai-cell-verification
- name: ChronologyEventCreateRequest
  property_count: 12
  slug: vaquill-ai-chronology-event-create-request
- name: ChronologyEvent
  property_count: 21
  slug: vaquill-ai-chronology-event
- name: ChronologyEventUpdateRequest
  property_count: 10
  slug: vaquill-ai-chronology-event-update-request
- name: ChronologyExportRequest
  property_count: 2
  slug: vaquill-ai-chronology-export-request
- name: ChronologyExport
  property_count: 5
  slug: vaquill-ai-chronology-export
- name: ChronologyExtractionStatus
  property_count: 6
  slug: vaquill-ai-chronology-extraction-status
- name: ComparisonCreateRequest
  property_count: 4
  slug: vaquill-ai-comparison-create-request
- name: ComparisonExportRequest
  property_count: 1
  slug: vaquill-ai-comparison-export-request
- name: ComparisonExport
  property_count: 3
  slug: vaquill-ai-comparison-export
- name: Comparison
  property_count: 13
  slug: vaquill-ai-comparison
- name: ComplianceCheck
  property_count: 21
  slug: vaquill-ai-compliance-check
- name: CreateWatchRequest
  property_count: 8
  slug: vaquill-ai-create-watch-request
- name: Document
  property_count: 14
  slug: vaquill-ai-document
- name: DocumentSummary
  property_count: 8
  slug: vaquill-ai-document-summary
- name: DocumentText
  property_count: 4
  slug: vaquill-ai-document-text
- name: DocumentUpdateRequest
  property_count: 1
  slug: vaquill-ai-document-update-request
- name: DraftCreateRequest
  property_count: 7
  slug: vaquill-ai-draft-create-request
- name: DraftReplaceRequest
  property_count: 5
  slug: vaquill-ai-draft-replace-request
- name: Draft
  property_count: 13
  slug: vaquill-ai-draft
- name: ExternalCreditBalanceResponse
  property_count: 9
  slug: vaquill-ai-external-credit-balance-response
- name: FactSetExport
  property_count: 5
  slug: vaquill-ai-fact-set-export
- name: FactSetGenerateRequest
  property_count: 1
  slug: vaquill-ai-fact-set-generate-request
- name: FactSet
  property_count: 12
  slug: vaquill-ai-fact-set
- name: FolderCreateRequest
  property_count: 3
  slug: vaquill-ai-folder-create-request
- name: Folder
  property_count: 6
  slug: vaquill-ai-folder
- name: FolderUpdateRequest
  property_count: 2
  slug: vaquill-ai-folder-update-request
- name: MatrixCellPatch
  property_count: 2
  slug: vaquill-ai-matrix-cell-patch
- name: MatrixCell
  property_count: 8
  slug: vaquill-ai-matrix-cell
- name: MatrixColumnPatch
  property_count: 8
  slug: vaquill-ai-matrix-column-patch
- name: Matrix
  property_count: 12
  slug: vaquill-ai-matrix
- name: Matter
  property_count: 20
  slug: vaquill-ai-matter
- name: MatterSummaryExportRequest
  property_count: 1
  slug: vaquill-ai-matter-summary-export-request
- name: MatterSummaryExport
  property_count: 4
  slug: vaquill-ai-matter-summary-export
- name: MatterSummaryGenerateRequest
  property_count: 1
  slug: vaquill-ai-matter-summary-generate-request
- name: MatterSummary
  property_count: 14
  slug: vaquill-ai-matter-summary
- name: NdaTriage
  property_count: 22
  slug: vaquill-ai-nda-triage
- name: Operation
  property_count: 10
  slug: vaquill-ai-operation
- name: Page[ComparisonHunk]
  property_count: 2
  slug: vaquill-ai-page-comparison-hunk
- name: Page[Document]
  property_count: 2
  slug: vaquill-ai-page-document
- name: Page[Fact]
  property_count: 2
  slug: vaquill-ai-page-fact
- name: Page[FactSet]
  property_count: 2
  slug: vaquill-ai-page-fact-set
- name: Page[Folder]
  property_count: 2
  slug: vaquill-ai-page-folder
- name: Page[MatterSummary]
  property_count: 2
  slug: vaquill-ai-page-matter-summary
- name: Page[Operation]
  property_count: 2
  slug: vaquill-ai-page-operation
- name: Page[WorkflowDefinition]
  property_count: 2
  slug: vaquill-ai-page-workflow-definition
- name: Page[WorkflowRun]
  property_count: 2
  slug: vaquill-ai-page-workflow-run
- name: PlaybookExtractionCreateRequest
  property_count: 4
  slug: vaquill-ai-playbook-extraction-create-request
- name: PlaybookExtraction
  property_count: 8
  slug: vaquill-ai-playbook-extraction
- name: PlaybookFromTemplateRequest
  property_count: 4
  slug: vaquill-ai-playbook-from-template-request
- name: Playbook
  property_count: 9
  slug: vaquill-ai-playbook
- name: PlaybookUpdateRequest
  property_count: 3
  slug: vaquill-ai-playbook-update-request
- name: ReviewCreateRequest
  property_count: 14
  slug: vaquill-ai-review-create-request
- name: Review
  property_count: 23
  slug: vaquill-ai-review
- name: SessionLawBodyResponse
  property_count: 25
  slug: vaquill-ai-session-law-body-response
- name: SessionLawResponse
  property_count: 46
  slug: vaquill-ai-session-law-response
- name: StatuteBodyResponse
  property_count: 20
  slug: vaquill-ai-statute-body-response
- name: StatuteCountRequest
  property_count: 9
  slug: vaquill-ai-statute-count-request
- name: StatuteSearchRequest
  property_count: 24
  slug: vaquill-ai-statute-search-request
- name: TemplateCreateRequest
  property_count: 4
  slug: vaquill-ai-template-create-request
- name: TemplateDetail
  property_count: 9
  slug: vaquill-ai-template-detail
- name: UploadCompleteRequest
  property_count: 1
  slug: vaquill-ai-upload-complete-request
- name: UploadFormats
  property_count: 5
  slug: vaquill-ai-upload-formats
- name: UploadInitiateRequest
  property_count: 6
  slug: vaquill-ai-upload-initiate-request
- name: UploadPartLink
  property_count: 3
  slug: vaquill-ai-upload-part-link
- name: UploadSession
  property_count: 5
  slug: vaquill-ai-upload-session
- name: WorkflowArtifactDownload
  property_count: 3
  slug: vaquill-ai-workflow-artifact-download
- name: WorkflowRunRequest
  property_count: 3
  slug: vaquill-ai-workflow-run-request
- name: WorkflowRun
  property_count: 12
  slug: vaquill-ai-workflow-run
jsonld:
- class_count: 120
  name: Vaquill Ai Context
  property_count: 429
  slug: vaquill-ai-context
layout: provider
mcp_servers:
- description: 'Hosted and local MCP server over the Vaquill Developer API (US primary law: statutes, regulations, constitutions, court rules, session laws, agency guidance, plus law-change watches) with a separate m'
  name: Vaquill MCP Server
  slug: vaquill-mcp-server
modified: '2026-10-07'
name: Vaquill AI
nav: Providers
network: true
overview: 'Vaquill AI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Board Watches API, Chronology API, Clients API, and 23 more. Tagged areas include Legal, Statutes, Regulations, Legal Research, and Law.


  The Vaquill AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vaquill AI''s developer surface includes changelog, sandbox, authentication, documentation, API reference, getting-started guide, pricing, and 57 more developer resources.'
plans:
- name: Vaquill AI Plans Pricing
  plan_count: 1
  slug: vaquill-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: Vaquill AI Rate Limits
  slug: vaquill-ai-rate-limits
- limit_count: 19
  name: Vaquill AI Workspace Rate Limits
  slug: vaquill-ai-workspace-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Vaquill AI API Rules
  rule_count: 73
  severity_counts:
    error: 52
    hint: 0
    info: 5
    warn: 16
  slug: vaquill-ai-rules
scopes:
- name: Vaquill AI Scopes
  scope_count: 38
  slug: vaquill-ai-scopes
  summary_line: 38 scopes
score:
  band: exemplar
  composite: 75.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.89
      facet: regulatory
      mean: 13.3
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 71.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.89
  coverage:
    artifact_dirs: 45
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 78.9
    developer_ergonomics: 71.5
    discoverability: 90.0
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 75.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 19.2
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vaquill-ai/vaquill-ai-2026-10-11T132844.png
security:
- kind: authentication
  name: Vaquill AI Authentication
  slug: vaquill-ai-authentication
  summary_line: apiKey/http/oauth2 · 5 schemes
- kind: domain-security
  name: Vaquill AI Domain Security
  slug: vaquill-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Vaquill AI Vulnerability Disclosure
  slug: vaquill-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Vaquill AI Trust Center
  slug: vaquill-ai-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: vaquill-ai-citation-resolution
  slug: vaquill-ai-citation-resolution
  url: https://artifacts.apis.io/vaquill-ai/skills/vaquill-ai-citation-resolution.md
- name: vaquill-ai-india-act-lookup
  slug: vaquill-ai-india-act-lookup
  url: https://artifacts.apis.io/vaquill-ai/skills/vaquill-ai-india-act-lookup.md
- name: vaquill-ai-law-change-watch
  slug: vaquill-ai-law-change-watch
  url: https://artifacts.apis.io/vaquill-ai/skills/vaquill-ai-law-change-watch.md
- name: vaquill-ai-statute-search
  slug: vaquill-ai-statute-search
  url: https://artifacts.apis.io/vaquill-ai/skills/vaquill-ai-statute-search.md
slug: vaquill-ai
tags:
- Legal
- Statutes
- Regulations
- Legal Research
- Law
- Compliance
- Legal Tech
- Government Data
- MCP
- India
- Contracts
website: https://www.vaquill.ai
---
