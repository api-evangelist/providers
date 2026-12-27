---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Painbase provides an MCP server and REST API for accessing market‑intelligence data about tech community pain points. Documentation is at the developer portal.
  name: Painbase API
  slug: painbase-api
- description: 'Painbase API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Painbase API
  slug: painbase-io-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/painbase-io/plans/painbase-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/painbase-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/painbase-io/rules/painbase-io-rules.yml
  title: ''
  type: Spectral
  url: rules/painbase-io-rules.yml
- group: design
  href: https://artifacts.apis.io/painbase-io/json-ld/painbase-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/painbase-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/painbase-io/vocabulary/painbase-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/painbase-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/painbase-io/data-model/painbase-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/painbase-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/painbase-io/security/painbase-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/painbase-io-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/painbase-io/conformance/painbase-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/painbase-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/painbase-io/llms/painbase-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/painbase-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/painbase-io/well-known/painbase-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/painbase-io-security.txt
- group: agent
  href: https://artifacts.apis.io/painbase-io/well-known/painbase-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/painbase-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/painbase-io/hosts/painbase-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/painbase-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/painbase-io/vendors/painbase-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/painbase-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://painbase.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://painbase.io/developer
- group: auth
  href: https://artifacts.apis.io/painbase-io/security/painbase-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/painbase-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/painbase-io/security/painbase-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/painbase-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://painbase.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://painbase.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://painbase.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://painbase.io/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://painbase.io/mcp
  - status: 200
    url: https://painbase.io/
  reason: partner-login
  state: gated
created: '2026-11-20'
description: Painbase is a market‑intelligence platform that reads Hacker News, App Store reviews, GitHub Issues and TabNews for complaints, then surfaces startup ideas built on the loudest pain. It helps founders validate concepts before building, offering searchable insights and trend analysis across tech communities.
image: https://painbase.io/og.jpg
json_schemas:
- name: GetApiV1ExportResponse
  property_count: 3
  slug: painbase-io-get-api-v1-export-response
jsonld:
- class_count: 1
  name: Painbase Io Context
  property_count: 3
  slug: painbase-io-context
layout: provider
modified: '2026-11-20'
name: Painbase
nav: Providers
network: true
overview: 'Painbase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Market Intelligence, Startup Ideas, Customer Complaints, and Technology Trends.


  The Painbase catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Painbase''s developer surface includes pricing and 19 more developer resources.'
plans:
- name: Painbase Plans Pricing
  plan_count: 2
  slug: painbase-io-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Painbase API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: painbase-io-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 28.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 19.7
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Painbase Domain Security
  slug: painbase-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Painbase Vulnerability Disclosure
  slug: painbase-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: painbase-io
tags:
- Company
- Market Intelligence
- Startup Ideas
- Customer Complaints
- Technology Trends
website: https://painbase.io/
---
