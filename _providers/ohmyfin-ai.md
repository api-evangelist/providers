---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Ohmyfin Agentic Access
  operation_count: 13
  slug: ohmyfin-ai-agentic-access
  summary_line: 13 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.ohmyfin.ai
  baseurl_source: declared
  description: 'The UK company register (Companies House) as our sanctions backend holds it: who a company is, who owns it (people with significant control, active and ended) and who runs it, plus its `sanctions` lin'
  name: Ohmyfin Company Search API
  slug: ohmyfin-ai-companysearch-api
- baseURL: https://api.ohmyfin.ai
  baseurl_source: declared
  description: Banks, BIC codes, and country reference data. Available without authentication (3 requests/day per IP). Higher limits with an API key.
  name: Ohmyfin Reference API
  slug: ohmyfin-ai-reference-api
- baseURL: https://api.ohmyfin.ai
  baseurl_source: declared
  description: Screen entities against 290 global watchlists including OFAC, EU, UK, and UN. Available without authentication (3 requests/day per IP). Higher limits with an API key.
  name: Ohmyfin Sanctions API
  slug: ohmyfin-ai-sanctions-api
- baseURL: https://api.ohmyfin.ai
  baseurl_source: declared
  description: 'One sales order checked before it is confirmed: the customer and the ship-to party against the sanctions lists, the destination country, each line''s HS code against export controls, and each coded lin'
  name: Ohmyfin Trade Check API
  slug: ohmyfin-ai-tradecheck-api
- baseURL: https://api.ohmyfin.ai
  baseurl_source: declared
  description: 'FX rates and currency intelligence for agentic treasury workflows. Data sources: **European Central Bank (ECB)** official reference rates — the same rates used by EU institutions, central banks, and f'
  name: Ohmyfin Treasury API
  slug: ohmyfin-ai-treasury-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/ohmyfin-ai/capabilities/ohmyfin-ai-capability-edges.yml
  title: Ohmyfin Business Capability Map
  type: CapabilityMap
  url: capabilities/ohmyfin-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ohmyfin-ai/agentic-access/ohmyfin-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ohmyfin-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/ohmyfin-ai/rate-limits/ohmyfin-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ohmyfin-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/rules/ohmyfin-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ohmyfin-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/json-ld/ohmyfin-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ohmyfin-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/vocabulary/ohmyfin-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ohmyfin-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ohmyfin-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/data-model/ohmyfin-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ohmyfin-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ohmyfin-ai/authentication/ohmyfin-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ohmyfin-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/errors/ohmyfin-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ohmyfin-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ohmyfin-ai/conformance/ohmyfin-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ohmyfin-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ohmyfin-ai/llms/ohmyfin-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ohmyfin-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/ohmyfin-ai/hosts/ohmyfin-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ohmyfin-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ohmyfin-ai/security/ohmyfin-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohmyfin-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ohmyfin.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ohmyfin.ai/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://ohmyfin.ai/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://ohmyfin.ai/register
- group: operate
  title: ''
  type: Support
  url: https://ohmyfin.ai/contacts
- group: company
  title: ''
  type: Blog
  url: https://ohmyfin.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ohmyfin.ai/subscription
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ohmyfin.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ohmyfin.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://ohmyfin.ai/register
- group: start
  title: ''
  type: Login
  url: https://ohmyfin.ai/sign-in
created: '2026-11-19'
description: Ohmyfin is an AI-powered treasury assistant providing cross‑border payment intelligence, data, and tools for finance teams. Founded in 2022, it offers APIs, an MCP server, and the Ohm AI assistant to help plan, validate, analyze, and screen international transactions, sourcing real‑time bank data, watchlists, and regulatory insights.
image: https://ohmyfin.ai/img/og-default.png?v=2
json_schemas:
- name: Bank
  property_count: 12
  slug: ohmyfin-ai-bank
- name: CoverageGate
  property_count: 9
  slug: ohmyfin-ai-coverage-gate
- name: FxRate
  property_count: 9
  slug: ohmyfin-ai-fx-rate
- name: ListFilter
  property_count: 6
  slug: ohmyfin-ai-list-filter
- name: SanctionsEntity
  property_count: 19
  slug: ohmyfin-ai-sanctions-entity
- name: SanctionsMatch
  property_count: 23
  slug: ohmyfin-ai-sanctions-match
jsonld:
- class_count: 28
  name: Ohmyfin Ai Context
  property_count: 182
  slug: ohmyfin-ai-context
layout: provider
modified: '2026-11-19'
name: Ohmyfin
nav: Providers
network: true
overview: 'Ohmyfin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Company Search API, Reference API, Sanctions API, and 2 more. Tagged areas include Payments, Treasury, Cross-Border Payments, Sanctions Screening, and Correspondent Banking.


  The Ohmyfin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ohmyfin''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
random_paper: 9
rate_limits:
- limit_count: 4
  name: Ohmyfin Rate Limits
  slug: ohmyfin-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Ohmyfin API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: ohmyfin-ai-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.95
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Ohmyfin Authentication
  slug: ohmyfin-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Ohmyfin Domain Security
  slug: ohmyfin-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: ohmyfin-ai-screen-entity
  slug: ohmyfin-ai-screen-entity
  url: https://artifacts.apis.io/ohmyfin-ai/skills/ohmyfin-ai-screen-entity.md
slug: ohmyfin-ai
tags:
- Payments
- Treasury
- Cross-Border Payments
- Sanctions Screening
- Correspondent Banking
- Financial Institutions
website: https://ohmyfin.ai/
---
