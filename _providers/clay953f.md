---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Clay953f Agentic Access
  operation_count: 16
  slug: clay953f-agentic-access
  summary_line: 16 operations · 7 acting
api_count: 1
apis:
- description: API documentation is available but machine‑readable specifications were not found.
  name: Clay API
  slug: clay-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Workspace credit balances.
  name: Clay953f Credits API
  phrasing_intents:
  - id: getCreditBalance
    intent: Check my workspace credit balance
    question: How many credits does my workspace have left?
  phrasing_ops: 1
  slug: clay953f-credits-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Authenticated user and workspace endpoints.
  name: Clay953f Me API
  phrasing_intents:
  - id: getPublicApiMe
    intent: Get the user and workspace behind my key
    question: Which Clay user and workspace does my API key belong to?
  phrasing_ops: 1
  slug: clay953f-me-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Routine discovery and execution endpoints.
  name: Clay953f Routines API
  phrasing_intents:
  - id: getRoutineRunBatchResults
    intent: Get results of a batch routine run
    question: How do I see the results of a batch routine run?
  - id: getRunResults
    intent: Get results of a routine run
    question: Can I page through the results of a routine run?
  - id: runRoutine
    intent: Run a routine on items
    question: How do I run a routine on a batch of items?
  - id: startRoutineRunBatch
    intent: Start a batch run from an uploaded file
    question: How do I run a routine over a large file I already uploaded?
  - id: runRoutineBatchUploadUrl
    intent: Get a URL to upload a batch JSONL file
    question: How do I upload the JSONL file for a batch routine run?
  phrasing_ops: 5
  slug: clay953f-routines-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Search creation and pagination endpoints.
  name: Clay953f Search API
  phrasing_intents:
  - id: createFilters
    intent: Create a search from structured filters (deprecated)
    question: How do I start a Clay search from a source type and filter fields with the older filters-mode?
  - id: fields
    intent: List filter fields for a source type (deprecated)
    question: Which filter fields and values does filters-mode accept for a source type?
  - id: run
    intent: Page a filters-mode search (deprecated)
    question: Can I still page results from a search I started in filters mode?
  - id: createQueryMode
    intent: Create a search from an advanced Clay query
    question: How do I start a Clay search from an advanced search query?
  - id: queryModeReference
    intent: Get the Clay search query reference
    question: What fields and grammar can I use in a Clay advanced search query?
  - id: runQueryMode
    intent: Page a query-mode search
    question: How do I get the next page of results for a query-mode search?
  phrasing_ops: 6
  slug: clay953f-search-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Structured table query endpoints.
  name: Clay953f Tables API
  phrasing_intents:
  - id: query
    intent: Run a structured query across tables
    question: How do I run a structured query across several Clay tables?
  phrasing_ops: 1
  slug: clay953f-tables-api
- baseURL: https://api.clay.com/public/v0
  baseurl_source: spec
  description: Search workflow runs by query.
  name: Clay953f Workflows Runs API
  phrasing_intents:
  - id: runQuery
    intent: Search workflow runs
    question: How do I find workflow runs that match a query?
  - id: queryReference
    intent: Get the workflow run query reference
    question: What fields and predicates can I use in a workflow run query?
  phrasing_ops: 2
  slug: clay953f-workflowsruns-api
artifact_total: 36
common:
- group: agent
  href: https://artifacts.apis.io/clay953f/agentic-access/clay953f-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/clay953f-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/clay953f/finops/clay953f-finops.yml
  title: ''
  type: FinOps
  url: finops/clay953f-finops.yml
- group: auth
  href: https://artifacts.apis.io/clay953f/well-known/clay953f-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clay953f-status-security.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.clay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://university.clay.com/docs
- group: other
  href: https://artifacts.apis.io/clay953f/capabilities/clay953f-capability-edges.yml
  title: Clay953f Business Capability Map
  type: CapabilityMap
  url: capabilities/clay953f-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/clay953f/plans/clay953f-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clay953f-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/clay953f/rules/clay953f-rules.yml
  title: ''
  type: Spectral
  url: rules/clay953f-rules.yml
- group: design
  href: https://artifacts.apis.io/clay953f/json-ld/clay953f-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clay953f-context.jsonld
- group: design
  href: https://artifacts.apis.io/clay953f/vocabulary/clay953f-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clay953f-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/clay953f/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clay953f/data-model/clay953f-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clay953f-data-model.yml
- group: operate
  href: https://artifacts.apis.io/clay953f/changelog/clay953f-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/clay953f-changelog.yml
- group: design
  href: https://artifacts.apis.io/clay953f/conventions/clay953f-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clay953f-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.clay.com
- group: auth
  href: https://artifacts.apis.io/clay953f/authentication/clay953f-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clay953f-authentication.yml
- group: design
  href: https://artifacts.apis.io/clay953f/errors/clay953f-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clay953f-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clay953f/conformance/clay953f-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clay953f-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clay953f/llms/clay953f-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clay953f-llms.txt
- group: other
  href: https://artifacts.apis.io/clay953f/a2a/clay953f-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/clay953f-a2a.yml
- group: auth
  href: https://artifacts.apis.io/clay953f/well-known/clay953f-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clay953f-security.txt
- group: auth
  href: https://artifacts.apis.io/clay953f/well-known/clay953f-community-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clay953f-community-security.txt
- group: auth
  href: https://artifacts.apis.io/clay953f/well-known/clay953f-clay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clay953f-clay-security.txt
- group: agent
  href: https://artifacts.apis.io/clay953f/well-known/clay953f-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clay953f-well-known.yml
- group: other
  href: https://artifacts.apis.io/clay953f/hosts/clay953f-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clay953f-hosts.yml
- group: other
  href: https://artifacts.apis.io/clay953f/vendors/clay953f-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clay953f-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.clay.com/glossary/webhooks
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.clay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clay.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clay.com/
- group: start
  title: ''
  type: Sandbox
  url: https://www.clay.com/fr/glossary/sandbox
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clay.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.clay.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.clay.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.clay.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.clay.com/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://developers.clay.com/
- group: auth
  href: https://artifacts.apis.io/clay953f/security/clay953f-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/clay953f-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/clay953f/security/clay953f-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clay953f-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clay.com
- group: commercial
  href: https://artifacts.apis.io/clay953f/terms/clay953f-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clay953f-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clay953f/privacy/clay953f-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clay953f-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clay953f/compliance/clay953f-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clay953f-compliance.yml
- group: other
  href: https://artifacts.apis.io/clay953f/eligibility/clay953f-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clay953f-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clay953f/ai-preferences/clay953f-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clay953f-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clay953f/data-license/clay953f-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clay953f-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.clay.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.clay.com/.well-known/skills/index.json
coverage:
  checked: '2026-10-08'
  detail: Developers portal returns HTML pages rendered via JavaScript, no OpenAPI or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://developers.clay.com/quickstart
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-08'
description: Clay is a data infrastructure platform that aggregates over 150 premium data sources and AI research agents into a single system, enabling users to run agentic workflows and launch go‑to‑market (GTM) plays that turn insights into revenue. It offers a 14‑day free trial with no credit card required, targeting marketers, sales teams, and product managers seeking automated growth workflows.
finops:
- has_sources: true
  method: derived
  name: Clay953f Finops
  primary_unit: subscription
  service_category: ''
  slug: clay953f-finops
  template: false
image: https://cdn.prod.website-files.com/61477f2c24a826836f969afe/6a3ab15061812432ead96f56_Clay_Homepage_og-image%201000.png
json_schemas:
- name: BatchResultsInProgress
  property_count: 4
  slug: clay953f-batch-results-in-progress
- name: CreateSearchRequest
  property_count: 2
  slug: clay953f-create-search-request
- name: CreateSearchResponse
  property_count: 1
  slug: clay953f-create-search-response
- name: NextQueryModeResultsResponse
  property_count: 0
  slug: clay953f-next-query-mode-results-response
- name: NextSearchResultsBody
  property_count: 1
  slug: clay953f-next-search-results-body
- name: NextSearchResultsResponse
  property_count: 3
  slug: clay953f-next-search-results-response
- name: QueryResponse
  property_count: 4
  slug: clay953f-query-response
- name: RunResultsComplete
  property_count: 6
  slug: clay953f-run-results-complete
- name: RunResultsInProgress
  property_count: 4
  slug: clay953f-run-results-in-progress
- name: RunRoutineRequest
  property_count: 2
  slug: clay953f-run-routine-request
- name: RunRoutineResponse
  property_count: 2
  slug: clay953f-run-routine-response
- name: RunsQueryReferenceResponse
  property_count: 1
  slug: clay953f-runs-query-reference-response
- name: RunsQueryRequest
  property_count: 3
  slug: clay953f-runs-query-request
- name: RunsQueryResponse
  property_count: 0
  slug: clay953f-runs-query-response
- name: SearchFieldsResponse
  property_count: 3
  slug: clay953f-search-fields-response
- name: StartBatchRequest
  property_count: 2
  slug: clay953f-start-batch-request
- name: StructuredQueryRequest
  property_count: 3
  slug: clay953f-structured-query-request
jsonld:
- class_count: 48
  name: Clay953F Context
  property_count: 89
  slug: clay953f-context
layout: provider
modified: '2026-10-08'
name: Clay953f
nav: Providers
network: true
overview: 'Clay953f publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Credits API, Me API, Routines API, and 4 more. Tagged areas include Data Marketplace, CRM Enrichment, and AI Agents.


  The Clay953f catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clay953f''s developer surface includes documentation, changelog, authentication, sandbox, pricing, engineering blog, getting-started guide, and 41 more developer resources.'
plans:
- name: Clay953f Plans Pricing
  plan_count: 3
  slug: clay953f-plans-pricing
- name: Clay953f Price Estimates
  plan_count: 0
  slug: clay953f-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Clay953f API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 6
    warn: 2
  slug: clay953f-rules
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.89
  coverage:
    artifact_dirs: 40
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 67.8
    developer_ergonomics: 50.6
    discoverability: 67.9
    operational_transparency: 45.2
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clay953f/clay953f-2026-11-03T124324.png
security:
- kind: authentication
  name: Clay953f Authentication
  slug: clay953f-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Clay953f Domain Security
  slug: clay953f-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Clay953f Vulnerability Disclosure
  slug: clay953f-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: clay953f-search-run-filtered
  slug: clay953f-search-run-filtered
  url: https://artifacts.apis.io/clay953f/skills/clay953f-search-run-filtered.md
- name: clay953f-search-workflow-runs
  slug: clay953f-search-workflow-runs
  url: https://artifacts.apis.io/clay953f/skills/clay953f-search-workflow-runs.md
- name: clay953f-start-routine-batch
  slug: clay953f-start-routine-batch
  url: https://artifacts.apis.io/clay953f/skills/clay953f-start-routine-batch.md
slug: clay953f
tags:
- Data Marketplace
- CRM Enrichment
- AI Agents
website: https://www.clay.com
---
