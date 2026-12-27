---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: partial
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RentSeek.ing Agentic Access
  operation_count: 7
  slug: rentseek-ing-agentic-access
  summary_line: 7 operations · 1 acting
api_count: 1
apis:
- baseURL: https://rentseek.ing/api
  baseurl_source: declared
  description: Metered company dossiers and deterministic filing-backed claim verification.
  name: RentSeek.ing Evidence API
  slug: rentseek-ing-evidence-api
- baseURL: https://rentseek.ing/api
  baseurl_source: declared
  description: Named executive officer compensation from proxy statements and annual reports.
  name: RentSeek.ing Executive Compensation API
  slug: rentseek-ing-executive-compensation-api
- baseURL: https://rentseek.ing/api
  baseurl_source: declared
  description: Structured product-feedback intake. Human triage owns disposition.
  name: RentSeek.ing Feedback API
  slug: rentseek-ing-feedback-api
- baseURL: https://rentseek.ing/api
  baseurl_source: declared
  description: Deterministic executive-compensation change events for recurring agent workflows.
  name: RentSeek.ing Material Changes API
  slug: rentseek-ing-material-changes-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/rentseek-ing/capabilities/rentseek-ing-capability-edges.yml
  title: RentSeek.ing Business Capability Map
  type: CapabilityMap
  url: capabilities/rentseek-ing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rentseek-ing/agentic-access/rentseek-ing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rentseek-ing-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/rules/rentseek-ing-rules.yml
  title: ''
  type: Spectral
  url: rules/rentseek-ing-rules.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/json-ld/rentseek-ing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rentseek-ing-context.jsonld
- group: design
  href: https://artifacts.apis.io/rentseek-ing/vocabulary/rentseek-ing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rentseek-ing-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/data-model/rentseek-ing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rentseek-ing-data-model.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/conventions/rentseek-ing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rentseek-ing-conventions.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/conventions/rentseek-ing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rentseek-ing-conventions.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/errors/rentseek-ing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rentseek-ing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rentseek-ing/conformance/rentseek-ing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rentseek-ing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rentseek-ing/llms/rentseek-ing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rentseek-ing-llms.txt
- group: agent
  href: https://artifacts.apis.io/rentseek-ing/well-known/rentseek-ing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rentseek-ing-well-known.yml
- group: other
  href: https://artifacts.apis.io/rentseek-ing/hosts/rentseek-ing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rentseek-ing-hosts.yml
- group: other
  href: https://artifacts.apis.io/rentseek-ing/vendors/rentseek-ing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rentseek-ing-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rentseek-ing/authentication/rentseek-ing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rentseek-ing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rentseek-ing/security/rentseek-ing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rentseek-ing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rentseek.ing/
created: '2026-11-23'
description: RentSeek.ing provides a public data platform that aggregates executive compensation information from SEC filings. It offers a REST API and MCP endpoints to query CEO pay, pay ratios, board compensation, and related metrics across public companies. The service aims to increase transparency in executive remuneration by delivering up‑to‑date, source‑linked data for analysts, journalists, and the public.
json_schemas:
- name: ChangeFeedResponse
  property_count: 8
  slug: rentseek-ing-change-feed-response
- name: ClaimEvidenceResponse
  property_count: 4
  slug: rentseek-ing-claim-evidence-response
- name: CompanyDossierResponse
  property_count: 10
  slug: rentseek-ing-company-dossier-response
- name: FeedbackReceipt
  property_count: 3
  slug: rentseek-ing-feedback-receipt
- name: FeedbackSubmission
  property_count: 10
  slug: rentseek-ing-feedback-submission
- name: TickersResponse
  property_count: 2
  slug: rentseek-ing-tickers-response
jsonld:
- class_count: 19
  name: Rentseek Ing Context
  property_count: 98
  slug: rentseek-ing-context
layout: provider
modified: '2026-11-23'
name: RentSeek.ing
nav: Providers
network: true
overview: 'RentSeek.ing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Evidence API, Executive Compensation API, Feedback API, and 1 more. Tagged areas include Executive Compensation, SEC Filings, Research, Rankings, and Data.


  The RentSeek.ing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RentSeek.ing''s developer surface includes authentication and 16 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: RentSeek.ing API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: rentseek-ing-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 73.6
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RentSeek.ing Authentication
  slug: rentseek-ing-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: RentSeek.ing Domain Security
  slug: rentseek-ing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rentseek-ing
tags:
- Executive Compensation
- SEC Filings
- Research
- Rankings
- Data
website: https://rentseek.ing/
---
