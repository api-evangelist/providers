---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 1
  name: riveterhq-com Agentic Access
  operation_count: 39
  slug: riveterhq-com-agentic-access
  summary_line: 39 operations · 21 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: Account and API key information
  name: riveterhq-com Account API
  phrasing_intents:
  - id: getAccount
    intent: Get my account details
    question: What plan is my API key on?
  phrasing_ops: 1
  slug: riveterhq-com-account-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: 'Templated list builds (`cds_...`): a list generation whose prompt and columns staff configured for your account, run with `parameters` and a `tier`. The rows land in a dataset named by the run''s `data'
  name: riveterhq-com Configured list builds API
  phrasing_intents:
  - id: buildConfiguredDataset
    intent: Build a configured list
    question: How do I run a reusable configured list template?
  phrasing_ops: 1
  slug: riveterhq-com-configured-list-builds-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: Tables Riveter keeps for you — rows you send or Riveter generates, filled column by column by an enrichment ([POST /enrich](#tag/enrich/post/enrich) with `dataset_id`). The preferred way to enrich dat
  name: riveterhq-com Datasets API
  phrasing_intents:
  - id: buildDataset
    intent: Create a dataset from rows or a prompt
    question: How do I create a dataset from a list of company names and a prompt?
  - id: listDatasets
    intent: List my account's datasets
    question: Which datasets do I have in Riveter?
  - id: getDataset
    intent: Read a dataset's structure and runs
    question: What input and output columns does a dataset have?
  - id: updateDataset
    intent: Rename or edit a dataset's columns
    question: How do I rename an input column on a dataset?
  - id: deleteDataset
    intent: Delete a dataset and its rows
    question: How do I delete a dataset and all of its rows?
  - id: listDatasetRows
    intent: List a dataset's rows
    question: What are the values in a dataset's rows?
  - id: addDatasetRows
    intent: Add rows to a dataset
    question: How do I append rows to an existing dataset?
  - id: deleteDatasetRows
    intent: Delete rows from a dataset
    question: How do I remove specific rows from a dataset?
  phrasing_ops: 15
  slug: riveterhq-com-datasets-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: Fill in new columns for rows — a dataset's rows ([POST /enrich](#tag/enrich/post/enrich) with `dataset_id`, the preferred way) or rows sent inline for a one-off — and manage saved enrichment configura
  name: riveterhq-com Enrich API
  phrasing_intents:
  - id: enrich
    intent: Fill new columns on rows of data
    question: How do I add company name and website columns to my rows?
  - id: getEnrichment
    intent: Get an enrichment recipe
    question: What columns and budget does an enrichment have?
  - id: updateEnrichment
    intent: Edit an enrichment
    question: Can I change the budget or tools on an existing enrichment?
  - id: deleteEnrichment
    intent: Delete an enrichment
    question: How do I delete an enrichment I no longer use?
  - id: createEnrichment
    intent: Create an enrichment recipe
    question: How do I create an enrichment that adds a column for company website?
  - id: listEnrichments
    intent: List enrichments
    question: Which enrichments exist on my account?
  phrasing_ops: 6
  slug: riveterhq-com-enrich-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: Reusable site scrape/extract recipes and their runs
  name: riveterhq-com Extractions API
  phrasing_intents:
  - id: runExtraction
    intent: Run an extraction
    question: How do I scrape a website with an extraction I already built?
  - id: createExtraction
    intent: Create a web extraction recipe
    question: How do I scrape structured records from a website?
  - id: getExtraction
    intent: Check an extraction's status
    question: Is my extraction ready to run yet?
  phrasing_ops: 3
  slug: riveterhq-com-extractions-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: A dataset filled again on a schedule, each cell compared with the previous run, with webhooks
  name: riveterhq-com Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Schedule a daily, weekly or monthly data fill
    question: How do I run an enrichment on a schedule and send changes to a webhook?
  - id: listMonitors
    intent: List my data enrichment monitors
    question: Which monitors are scheduled to fill my dataset?
  - id: getMonitor
    intent: Get a monitor's schedule and next run
    question: When does a particular monitor run next?
  - id: updateMonitor
    intent: Pause, resume or change a monitor's webhook
    question: How do I pause a monitor without deleting it?
  - id: listMonitorRuns
    intent: List a monitor's run history
    question: Did my monitor's runs succeed or fail?
  phrasing_ops: 5
  slug: riveterhq-com-monitors-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: 'The uniform lifecycle for every async operation — status, results, stop. **The run** (returned by kickoffs and every `/runs` endpoint): ```json { "id": "run_018f6a70-1234-7abc-89ab-0123456789ab", "typ'
  name: riveterhq-com Runs API
  phrasing_intents:
  - id: getRun
    intent: Check a run's status and progress
    question: Has my enrichment run finished yet?
  - id: getRunResult
    intent: Get the output of a finished run
    question: Where do I read the extracted records from a finished run?
  - id: stopRun
    intent: Stop a run early
    question: Can I cancel a run that's taking too long?
  - id: listRuns
    intent: List all runs on the account
    question: What enrichment runs have I run this month?
  - id: runsSummary
    intent: Get run counts by status
    question: How many runs are in progress across my account right now?
  phrasing_ops: 5
  slug: riveterhq-com-runs-api
- baseURL: https://api.riveterhq.com/v1
  baseurl_source: declared
  description: Synchronous and quick utilities — web search and scraping.
  name: riveterhq-com Tools API
  phrasing_intents:
  - id: quickSearch
    intent: Run a web search and get results back
    question: How do I search the web for a company's NAICS code and get the answer back right away?
  - id: searchAgent
    intent: Ask a question and get an answer back
    question: How do I ask a single question and get an answer without setting up an enrichment?
  - id: scrape
    intent: Scrape a webpage and return its text
    question: How do I scrape a webpage and get the text content back immediately?
  phrasing_ops: 3
  slug: riveterhq-com-tools-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/riveterhq-com/capabilities/riveterhq-com-capability-edges.yml
  title: riveterhq-com Business Capability Map
  type: CapabilityMap
  url: capabilities/riveterhq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/riveterhq-com/agentic-access/riveterhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/riveterhq-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/riveterhq-com/rate-limits/riveterhq-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/riveterhq-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/riveterhq-com/plans/riveterhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riveterhq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/rules/riveterhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/riveterhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/json-ld/riveterhq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riveterhq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/riveterhq-com/vocabulary/riveterhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riveterhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/riveterhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/data-model/riveterhq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riveterhq-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/conventions/riveterhq-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/riveterhq-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/conventions/riveterhq-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/riveterhq-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/riveterhq-com/authentication/riveterhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/riveterhq-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/riveterhq-com/lifecycle/riveterhq-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/riveterhq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/lifecycle/riveterhq-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/riveterhq-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/errors/riveterhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/riveterhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/riveterhq-com/conformance/riveterhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riveterhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riveterhq-com/llms/riveterhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riveterhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/riveterhq-com/mcp/riveterhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/riveterhq-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/riveterhq-com/well-known/riveterhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riveterhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/riveterhq-com/hosts/riveterhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riveterhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/riveterhq-com/vendors/riveterhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/riveterhq-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/riveterhq-com/packages/riveterhq-com-packages.yml
  title: ''
  type: SDKs
  url: packages/riveterhq-com-packages.yml
- group: build
  href: https://artifacts.apis.io/riveterhq-com/packages/riveterhq-com-packages.yml
  title: ''
  type: Packages
  url: packages/riveterhq-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.riveterhq.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.riveterhq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riveterhq.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.riveterhq.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.riveterhq.com/press
- group: start
  title: ''
  type: Login
  url: https://app.riveterhq.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.riveterhq.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.riveterhq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.riveterhq.com
- group: auth
  href: https://artifacts.apis.io/riveterhq-com/security/riveterhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riveterhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riveterhq.com/
- group: other
  href: https://artifacts.apis.io/riveterhq-com/privacy/riveterhq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/riveterhq-com-privacy-policy.yml
created: '2026-10-31'
description: Riveter provides an AI‑powered web data extraction and enrichment API that lets developers describe data needs in plain language. Its agents search the live web, navigate pages, handle bot detection and proxies, and return structured datasets via a single API endpoint. The platform supports PDFs, images, and third‑party APIs, offering scalable, reliable access for e‑commerce, marketing, finance, product engineering, and more.
finops:
- has_sources: true
  method: derived
  name: riveterhq-com Finops
  primary_unit: ''
  service_category: ''
  slug: riveterhq-com-finops
  template: true
image: https://www.riveterhq.com/images/Meta-image.jpg
json_schemas:
- name: Account
  property_count: 4
  slug: riveterhq-com-account
- name: ApiKeyInfo
  property_count: 3
  slug: riveterhq-com-api-key-info
- name: DatasetRow
  property_count: 8
  slug: riveterhq-com-dataset-row
- name: Dataset
  property_count: 12
  slug: riveterhq-com-dataset
- name: Enrichment
  property_count: 12
  slug: riveterhq-com-enrichment
- name: Monitor
  property_count: 22
  slug: riveterhq-com-monitor
- name: Run
  property_count: 19
  slug: riveterhq-com-run
- name: ToolCatalog
  property_count: 2
  slug: riveterhq-com-tool-catalog
jsonld:
- class_count: 34
  name: Riveterhq Com Context
  property_count: 158
  slug: riveterhq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.riveterhq.com requiring an API key.
  name: riveterhq-com MCP Server
  slug: riveterhq-com-mcp-yml
modified: '2026-10-31'
name: riveterhq-com
nav: Providers
network: true
overview: 'riveterhq-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Configured list builds API, Datasets API, and 5 more. Tagged areas include Artificial Intelligence, Web Data, Extraction, Data Enrichment, and Automation.


  The riveterhq-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  riveterhq-com''s developer surface includes authentication, support, pricing, engineering blog, documentation, API reference, and 29 more developer resources.'
plans:
- name: riveterhq-com Plans Pricing
  plan_count: 3
  slug: riveterhq-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: riveterhq-com Rate Limits
  slug: riveterhq-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: riveterhq-com API Rules
  rule_count: 17
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 2
  slug: riveterhq-com-rules
score:
  band: strong
  composite: 57.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.47
  coverage:
    artifact_dirs: 43
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 83.6
    developer_ergonomics: 48.1
    discoverability: 76.7
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/riveterhq-com/riveterhq-com-2026-11-03T142334.png
security:
- kind: authentication
  name: riveterhq-com Authentication
  slug: riveterhq-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: riveterhq-com Domain Security
  slug: riveterhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: riveterhq-com-enrich
  slug: riveterhq-com-enrich
  url: https://artifacts.apis.io/riveterhq-com/skills/riveterhq-com-enrich.md
slug: riveterhq-com
tags:
- Artificial Intelligence
- Web Data
- Extraction
- Data Enrichment
- Automation
website: https://riveterhq.com/
---
