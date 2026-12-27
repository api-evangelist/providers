---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: broadcastwell-com Agentic Access
  operation_count: 35
  slug: broadcastwell-com-agentic-access
  summary_line: 35 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Account API from broadcastwell-com — 6 operation(s) for account.
  name: broadcastwell-com Account API
  phrasing_intents:
  - id: getChecklist
    intent: Read the buyer's checklist
    question: What does the buyer's checklist cover?
  - id: getKpi
    intent: Read the three KPI numbers
    question: What are the three KPI numbers?
  - id: getPipelineProof
    intent: Read the Proof Page
    question: What questions are on the Proof Page?
  - id: getMe
    intent: See which account the key reads
    question: Which accounts can my key read?
  - id: askQuestion
    intent: Ask a live question
    question: How do I ask a live question through the API?
  - id: getAccount
    intent: Get one account's details
    question: What does the API return for a single account?
  phrasing_ops: 6
  slug: broadcastwell-com-account-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Alerts API from broadcastwell-com — 1 operation(s) for alerts.
  name: broadcastwell-com Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List interval alerts between runs
    question: When did the interval between scheduled runs move between two runs?
  phrasing_ops: 1
  slug: broadcastwell-com-alerts-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Briefs API from broadcastwell-com — 2 operation(s) for briefs.
  name: broadcastwell-com Briefs API
  phrasing_intents:
  - id: listBriefs
    intent: List Pre-Call Briefs
    question: What Pre-Call Briefs are available for my account?
  - id: getBrief
    intent: Get one Pre-Call Brief with receipts
    question: What did the five AI products say about a specific deal on a given date?
  phrasing_ops: 2
  slug: broadcastwell-com-briefs-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Displacement API from broadcastwell-com — 1 operation(s) for displacement.
  name: broadcastwell-com Displacement API
  phrasing_intents:
  - id: listDisplacement
    intent: Find who was named in answers
    question: Who did people name in answers that did not mention the client?
  phrasing_ops: 1
  slug: broadcastwell-com-displacement-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Fixes API from broadcastwell-com — 2 operation(s) for fixes.
  name: broadcastwell-com Fixes API
  phrasing_intents:
  - id: listRunFixes
    intent: List fixes applied to a run
    question: Which fixes were applied to a specific scheduled run?
  - id: listFixes
    intent: List all fixes across an account
    question: What fixes have been applied across my whole account?
  phrasing_ops: 2
  slug: broadcastwell-com-fixes-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The History API from broadcastwell-com — 1 operation(s) for history.
  name: broadcastwell-com History API
  phrasing_intents:
  - id: getHistory
    intent: Get scheduled run history for an account
    question: What intervals did each engine and question type report for my account?
  phrasing_ops: 1
  slug: broadcastwell-com-history-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Index API from broadcastwell-com — 2 operation(s) for index.
  name: broadcastwell-com Index API
  phrasing_intents:
  - id: checkCategoryExclusive
    intent: Check whether a category is exclusive
    question: Is a given category locked for the Fix Sprint?
  - id: lookupIndex
    intent: Look up a company in the Absence Index
    question: Is a company in the Absence Index release 2026-09?
  phrasing_ops: 2
  slug: broadcastwell-com-index-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Method API from broadcastwell-com — 1 operation(s) for method.
  name: broadcastwell-com Method API
  phrasing_intents:
  - id: getMethod
    intent: Read the Method definition and limits
    question: What does Method define and what are its limits?
  phrasing_ops: 1
  slug: broadcastwell-com-method-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Proof API from broadcastwell-com — 2 operation(s) for proof.
  name: broadcastwell-com Proof API
  phrasing_intents:
  - id: listProof
    intent: Get lift proof for an account
    question: How do I see the lift proof for my account?
  - id: getProof
    intent: Get one experiment's proof
    question: What lift did one experiment report?
  phrasing_ops: 2
  slug: broadcastwell-com-proof-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  conformant_ops: 3
  description: The Public API from broadcastwell-com — 4 operation(s) for public.
  name: broadcastwell-com Public API
  phrasing_intents:
  - id: listIndexCategories
    intent: List the Absence Index categories
    question: What categories are in the Absence Index?
  - id: getIndexCategory
    intent: Get the vendors named in one category
    question: Which vendors are cited in the Absence Index for a given category?
  - id: listPublicFixRuns
    intent: List Public Fix runs
    question: What Public Fix runs are open to visitors?
  - id: getPublicFixRun
    intent: View one Public Fix run
    question: What does a specific Public Fix run contain?
  phrasing_ops: 4
  slug: broadcastwell-com-public-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Questions API from broadcastwell-com — 2 operation(s) for questions.
  name: broadcastwell-com Questions API
  phrasing_intents:
  - id: listQuestions
    intent: List questions in a broadcast run
    question: What questions were asked in a broadcast run?
  - id: getQuestion
    intent: Get one question from a broadcast run
    question: Which engine answered a particular question in a run?
  phrasing_ops: 2
  slug: broadcastwell-com-questions-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Receipts API from broadcastwell-com — 2 operation(s) for receipts.
  name: broadcastwell-com Receipts API
  phrasing_intents:
  - id: listReceipts
    intent: List the answers and verdicts from a run
    question: Which answers did my agent give in a scheduled run and what verdict did it get?
  - id: getReceipt
    intent: Get one answer and verdict from a run
    question: What was the verdict on a specific answer in a run?
  phrasing_ops: 2
  slug: broadcastwell-com-receipts-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Record API from broadcastwell-com — 2 operation(s) for record.
  name: broadcastwell-com Record API
  phrasing_intents:
  - id: listRecords
    intent: List released record checks
    question: Which AI engines stated what on which dates for my account?
  - id: getRecord
    intent: Get one record check
    question: Can I fetch a single record check by id?
  phrasing_ops: 2
  slug: broadcastwell-com-record-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Runs API from broadcastwell-com — 4 operation(s) for runs.
  name: broadcastwell-com Runs API
  phrasing_intents:
  - id: listRuns
    intent: List an account's runs
    question: What runs has my account done, newest first?
  - id: getRun
    intent: Get one run
    question: How do I see the details of a single run?
  - id: getRunSummary
    intent: Summarize a run's results
    question: What were the named rates for each engine and question type in a run?
  - id: compareRuns
    intent: Compare two runs
    question: How do I compare two runs to see what changed?
  phrasing_ops: 4
  slug: broadcastwell-com-runs-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Sources API from broadcastwell-com — 1 operation(s) for sources.
  name: broadcastwell-com Sources API
  phrasing_intents:
  - id: listSources
    intent: List sources cited in a scheduled run
    question: Which sources did my scheduled answers cite in a run?
  phrasing_ops: 1
  slug: broadcastwell-com-sources-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Standard API from broadcastwell-com — 1 operation(s) for standard.
  name: broadcastwell-com Standard API
  phrasing_intents:
  - id: getVendorFactsSchema
    intent: Get the vendor facts file schema
    question: What does the vendor facts file schema look like?
  phrasing_ops: 1
  slug: broadcastwell-com-standard-api
- baseURL: https://app.broadcastwell.com/api/v1
  baseurl_source: declared
  description: The Vendors API from broadcastwell-com — 1 operation(s) for vendors.
  name: broadcastwell-com Vendors API
  phrasing_intents:
  - id: getVendorFacts
    intent: Get a vendor's approved facts
    question: What does the approved facts page say about a vendor?
  phrasing_ops: 1
  slug: broadcastwell-com-vendors-api
artifact_total: 42
asyncapis:
- description: ''
  name: Broadcastwell Com Webhooks
  slug: broadcastwell-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/broadcastwell-com/agentic-access/broadcastwell-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/broadcastwell-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/rules/broadcastwell-com-rules.yml
  title: ''
  type: Spectral
  url: rules/broadcastwell-com-rules.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/json-ld/broadcastwell-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/broadcastwell-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/vocabulary/broadcastwell-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/broadcastwell-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/broadcastwell-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/asyncapi/broadcastwell-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/broadcastwell-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/data-model/broadcastwell-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/broadcastwell-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/errors/broadcastwell-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/broadcastwell-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/broadcastwell-com/conformance/broadcastwell-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/broadcastwell-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/broadcastwell-com/llms/broadcastwell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/broadcastwell-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/broadcastwell-com/mcp/broadcastwell-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/broadcastwell-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/broadcastwell-com/well-known/broadcastwell-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/broadcastwell-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/broadcastwell-com/hosts/broadcastwell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/broadcastwell-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/broadcastwell-com/vendors/broadcastwell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/broadcastwell-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://broadcastwell.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://index.broadcastwell.com/vendors/procore/construction-project-management/releases/2026-09.1/
- group: docs
  title: ''
  type: APIReference
  url: https://broadcastwell.com/developers
- group: auth
  href: https://artifacts.apis.io/broadcastwell-com/security/broadcastwell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/broadcastwell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://broadcastwell.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.broadcastwell.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.broadcastwell.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.broadcastwell.com/launchpad/
- group: operate
  title: ''
  type: Support
  url: https://broadcastwell.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://broadcastwell.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://broadcastwell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://broadcastwell.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.broadcastwell.com/signin
- group: commercial
  href: https://artifacts.apis.io/broadcastwell-com/terms/broadcastwell-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/broadcastwell-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/broadcastwell-com/privacy/broadcastwell-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/broadcastwell-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/broadcastwell-com/eligibility/broadcastwell-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/broadcastwell-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/broadcastwell-com/data-license/broadcastwell-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/broadcastwell-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.broadcastwell.com/mcp
  - status: 200
    url: https://broadcastwell.com/
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Broadcastwell provides Answer Operations services that turn the Absence Index into actionable buyer answers, building, maintaining, and warranting content on client websites. They offer repair of individual answers, agency audits, sprint programs, and ongoing care plans, with transparent pricing and a refund policy. Their platform integrates AI-driven research, source-backed evidence, and a structured workflow to deliver fast, reliable content updates for software companies and agencies.
image: https://broadcastwell.com/favicon.png
json_schemas:
- name: Alert
  property_count: 8
  slug: broadcastwell-com-alert
- name: DisplacementQuestion
  property_count: 5
  slug: broadcastwell-com-displacement-question
- name: Fix
  property_count: 7
  slug: broadcastwell-com-fix
- name: HistoryScope
  property_count: 5
  slug: broadcastwell-com-history-scope
- name: IndexCategoryList
  property_count: 4
  slug: broadcastwell-com-index-category-list
- name: IndexCategoryRecord
  property_count: 9
  slug: broadcastwell-com-index-category-record
- name: IndexLookup
  property_count: 8
  slug: broadcastwell-com-index-lookup
- name: Method
  property_count: 5
  slug: broadcastwell-com-method
- name: Pagination
  property_count: 3
  slug: broadcastwell-com-pagination
- name: ProofResult
  property_count: 11
  slug: broadcastwell-com-proof-result
- name: Question
  property_count: 8
  slug: broadcastwell-com-question
- name: Receipt
  property_count: 11
  slug: broadcastwell-com-receipt
- name: Run
  property_count: 8
  slug: broadcastwell-com-run
- name: RunSummary
  property_count: 4
  slug: broadcastwell-com-run-summary
- name: Source
  property_count: 6
  slug: broadcastwell-com-source
jsonld:
- class_count: 24
  name: Broadcastwell Com Context
  property_count: 118
  slug: broadcastwell-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at app.broadcastwell.com.
  name: broadcastwell-com MCP Server
  slug: broadcastwell-com-mcp-yml
modified: '2026-10-29'
name: broadcastwell-com
nav: Providers
network: true
overview: 'broadcastwell-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Alerts API, Briefs API, and 14 more. Tagged areas include Company, Artificial Intelligence, Answer Operations, Software-as-a-Service, and Marketing.


  The broadcastwell-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  broadcastwell-com''s developer surface includes changelog, API reference, documentation, getting-started guide, support, pricing, and 25 more developer resources.'
plans:
- name: broadcastwell-com Plans Pricing
  plan_count: 0
  slug: broadcastwell-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: broadcastwell-com Rate Limits
  slug: broadcastwell-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: broadcastwell-com API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: broadcastwell-com-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.81
  coverage:
    artifact_dirs: 40
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 74.7
    developer_ergonomics: 48.1
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/broadcastwell-com/broadcastwell-com-2026-11-03T122651.png
security:
- kind: authentication
  name: broadcastwell-com Authentication
  slug: broadcastwell-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: broadcastwell-com Domain Security
  slug: broadcastwell-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: broadcastwell-get-vendor-facts
  slug: broadcastwell-com-get-vendor-facts
  url: https://artifacts.apis.io/broadcastwell-com/skills/broadcastwell-com-get-vendor-facts.md
slug: broadcastwell-com
tags:
- Company
- Artificial Intelligence
- Answer Operations
- Software-as-a-Service
- Marketing
website: https://broadcastwell.com/
---
