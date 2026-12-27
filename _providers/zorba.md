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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 23.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://marketplace-api.getzorba.com
  baseurl_source: declared
  description: 'REST API for Zorba buyers: list the latest off-market single-family rental deals matching your buy box (address, asking price, ARV, gross rent, property type, photos, HOA details) and create webhooks '
  name: Zorba Buyers Marketplace API
  slug: zorba-api
artifact_total: 9
asyncapis:
- description: ''
  name: Zorba Webhooks
  slug: zorba-webhooks
common:
- group: design
  href: https://artifacts.apis.io/zorba/rules/zorba-rules.yml
  title: ''
  type: Spectral
  url: rules/zorba-rules.yml
- group: design
  href: https://artifacts.apis.io/zorba/vocabulary/zorba-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zorba-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zorba/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zorba/asyncapi/zorba-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zorba-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zorba/conventions/zorba-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zorba-conventions.yml
- group: start
  href: https://artifacts.apis.io/zorba/sandbox/zorba-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zorba-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/zorba/authentication/zorba-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zorba-authentication.yml
- group: design
  href: https://artifacts.apis.io/zorba/conformance/zorba-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zorba-conformance.yml
- group: other
  href: https://artifacts.apis.io/zorba/hosts/zorba-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zorba-hosts.yml
- group: other
  href: https://artifacts.apis.io/zorba/vendors/zorba-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zorba-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getzorba.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getzorba.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.getzorba.com
- group: auth
  href: https://artifacts.apis.io/zorba/security/zorba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zorba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getzorba.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getzorba.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getzorba.com/
- group: start
  title: ''
  type: Login
  url: https://buy.getzorba.com/
created: '2026-12-24'
description: Zorba (Zorba, Inc.) is a Y Combinator-backed single-family rental (SFR) and build-to-rent (BTR) investment platform that uses AI and institutional-grade data to source, underwrite, acquire, renovate, lease and manage rental homes. Its Buyers Marketplace API gives investors programmatic access to off-market deals matching their buy box, by polling a paginated deal list or by registering webhooks for new offers and price drops.
layout: provider
modified: '2026-12-24'
name: Zorba
nav: Providers
network: true
overview: 'Zorba is listed with 1 API on the [APIs.io](https://apis.io/) network: Buyers Marketplace API. Tagged areas include Company, Real Estate, Single-Family Rental, Property Investment, and PropTech.


  The Zorba catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zorba''s developer surface includes sandbox, authentication, engineering blog, documentation, API reference, and 13 more developer resources.'
plans:
- name: Zorba Plans Pricing
  plan_count: 0
  slug: zorba-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Zorba Rate Limits
  slug: zorba-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Zorba API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: zorba-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 20.3
    developer_ergonomics: 39.0
    discoverability: 62.5
    operational_transparency: 7.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zorba Authentication
  slug: zorba-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zorba Domain Security
  slug: zorba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: zorba-poll-deals
  slug: zorba-poll-deals
  url: https://artifacts.apis.io/zorba/skills/zorba-poll-deals.md
- name: zorba-subscribe-deal-webhooks
  slug: zorba-subscribe-deal-webhooks
  url: https://artifacts.apis.io/zorba/skills/zorba-subscribe-deal-webhooks.md
slug: zorba
tags:
- Company
- Real Estate
- Single-Family Rental
- Property Investment
- PropTech
- Deals
- Webhook
website: https://www.getzorba.com/
---
