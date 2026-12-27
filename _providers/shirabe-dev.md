---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: shirabe-dev Agentic Access
  operation_count: 5
  slug: shirabe-dev-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://shirabe.dev
  baseurl_source: declared
  conformant_ops: 0
  description: 暦情報の取得
  name: shirabe-dev Calendar API
  phrasing_intents:
  - id: getCalendarByDate
    intent: Get one day's Japanese calendar info
    question: Is a given day a big good day for weddings?
  - id: getCalendarRange
    intent: Get calendar info for a date range
    question: Which days in a range are good for moving?
  - id: getBestDays
    intent: Find top-scoring days for a purpose
    question: What are the best days for a wedding in a month?
  phrasing_ops: 3
  slug: shirabe-dev-calendar-api
- baseURL: https://shirabe.dev
  baseurl_source: declared
  description: 複合正規化（住所・人名・法人番号・暦を 1 コールで横断）
  name: shirabe-dev Hub API
  phrasing_intents:
  - id: enrichRecord
    intent: Normalize address, name, company and date in one call
    question: How do I clean up a customer record with address, name and company number in one request?
  phrasing_ops: 1
  slug: shirabe-dev-hub-api
- baseURL: https://shirabe.dev
  baseurl_source: declared
  conformant_ops: 1
  description: システム情報
  name: shirabe-dev System API
  phrasing_intents:
  - id: getHealth
    intent: Check the API server health
    question: Is the Shirabe Calendar API up and running?
  phrasing_ops: 1
  slug: shirabe-dev-system-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/shirabe-dev/capabilities/shirabe-dev-capability-edges.yml
  title: shirabe-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/shirabe-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/shirabe-dev/agentic-access/shirabe-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shirabe-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shirabe-dev/plans/shirabe-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shirabe-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shirabe-dev/rules/shirabe-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/shirabe-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/shirabe-dev/json-ld/shirabe-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shirabe-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/shirabe-dev/vocabulary/shirabe-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shirabe-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shirabe-dev/data-model/shirabe-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shirabe-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/shirabe-dev/errors/shirabe-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shirabe-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shirabe-dev/conformance/shirabe-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shirabe-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shirabe-dev/llms/shirabe-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shirabe-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/shirabe-dev/hosts/shirabe-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shirabe-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/shirabe-dev/vendors/shirabe-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shirabe-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/shirabe-dev/packages/shirabe-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/shirabe-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/shirabe-dev/packages/shirabe-dev-packages.yml
  title: ''
  type: Packages
  url: packages/shirabe-dev-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/techwell-inc-jp
- group: docs
  title: ''
  type: APIReference
  url: https://shirabe.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/shirabe-dev/authentication/shirabe-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shirabe-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shirabe-dev/security/shirabe-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shirabe-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shirabe.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://shirabe.dev/calendar/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://shirabe.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shirabe.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shirabe.dev/privacy
- group: commercial
  href: https://artifacts.apis.io/shirabe-dev/terms/shirabe-dev-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shirabe-dev-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shirabe-dev/privacy/shirabe-dev-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shirabe-dev-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shirabe-dev/eligibility/shirabe-dev-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shirabe-dev-eligibility.yml
created: '2026-10-31'
description: 'Shirabe is an API platform providing deterministic Japanese data via four REST APIs: calendar, address normalization, Japanese text processing, and corporate number verification. It guarantees consistent JSON schema responses, low cost per call, and includes attribution to public data sources. The service offers free tier usage without registration and targets AI agents needing reliable factual data.'
finops:
- has_sources: true
  method: derived
  name: shirabe-dev Finops
  primary_unit: subscription
  service_category: ''
  slug: shirabe-dev-finops
  template: false
image: https://shirabe.dev/og-default.svg
json_schemas:
- name: BestDaysResponse
  property_count: 4
  slug: shirabe-dev-best-days-response
- name: CalendarRangeResponse
  property_count: 3
  slug: shirabe-dev-calendar-range-response
- name: CalendarResponse
  property_count: 10
  slug: shirabe-dev-calendar-response
- name: EnrichRequest
  property_count: 2
  slug: shirabe-dev-enrich-request
- name: EnrichResponse
  property_count: 2
  slug: shirabe-dev-enrich-response
- name: HealthResponse
  property_count: 3
  slug: shirabe-dev-health-response
jsonld:
- class_count: 21
  name: Shirabe Dev Context
  property_count: 48
  slug: shirabe-dev-context
layout: provider
modified: '2026-10-31'
name: shirabe-dev
nav: Providers
network: true
overview: 'shirabe-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calendar API, Hub API, and System API. Tagged areas include API Platform, Japanese Data, Free Tier, and AI Integration.


  The shirabe-dev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  shirabe-dev''s developer surface includes API reference, authentication, documentation, pricing, and 22 more developer resources.'
plans:
- name: shirabe-dev Plans Pricing
  plan_count: 3
  slug: shirabe-dev-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: shirabe-dev API Rules
  rule_count: 19
  severity_counts:
    error: 15
    hint: 0
    info: 3
    warn: 1
  slug: shirabe-dev-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.5
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shirabe-dev/shirabe-dev-2026-11-03T143132.png
security:
- kind: authentication
  name: shirabe-dev Authentication
  slug: shirabe-dev-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: shirabe-dev Domain Security
  slug: shirabe-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shirabe-dev
tags:
- API Platform
- Japanese Data
- Free Tier
- AI Integration
website: https://shirabe.dev/
---
