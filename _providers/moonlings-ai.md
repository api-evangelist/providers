---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Raw API endpoints used by Moonlings AI for report generation and data access.
  name: Moonlings AI API
  slug: moonlings-ai-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/moonlings-ai/well-known/moonlings-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonlings-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/moonlings-ai/hosts/moonlings-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonlings-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/moonlings-ai/vendors/moonlings-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moonlings-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://moonlings.ai/sign-in
- group: auth
  href: https://artifacts.apis.io/moonlings-ai/security/moonlings-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonlings-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonlings.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://moonlings.ai/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://moonlings.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moonlings.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moonlings.ai/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI or other machine‑readable contract is published; only human‑readable docs are available.
  evidence:
  - status: 404
    url: https://api.moonlings.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Moonlings AI provides a personalized weekly business briefing service that delivers three actionable insights each Monday morning via email. By aggregating competitor data, market trends, and local opportunities, it helps small businesses make informed decisions without needing a dashboard or software. The service is subscription‑based, with the first two briefings free, and aims to save owners time on research while highlighting pricing adjustments, new developments, and customer engagement tactics. Moonlings AI LLC operates as a SaaS platform focused on local market intelligence and actionable recommendations for SMBs.
layout: provider
modified: '2026-11-19'
name: Moonlings AI
nav: Providers
network: true
overview: 'Moonlings AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Business Intelligence, Email Newsletter, and Market Research.


  Moonlings AI''s developer surface includes documentation, pricing, and 8 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 14.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonlings AI Domain Security
  slug: moonlings-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: moonlings-ai
tags:
- Company
- Software-as-a-Service
- Business Intelligence
- Email Newsletter
- Market Research
website: https://moonlings.ai/
---
