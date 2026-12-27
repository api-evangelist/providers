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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Neolix AI provides an API referenced on their website but no public machine‑readable contract was found.
  name: Neolix AI API
  slug: neolix-ai-api
artifact_total: 2
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neolix.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neolix.ai/en/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.neolix.ai/en/news
- group: company
  title: ''
  type: Website
  url: https://www.neolix.ai
- group: other
  href: https://artifacts.apis.io/neolix-ai/hosts/neolix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neolix-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/neolix-ai/security/neolix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neolix-ai-domain-security.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.neolix.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Neolix AI provides an intelligence‑first autonomous delivery platform that leverages AI‑driven robotics to handle logistics from last‑mile to line‑haul. The company offers scalable solutions for urban and intercity freight transport, optimizing routes, safety, and operational efficiency across diverse supply chains. Their technology includes mapless autonomous driving, spatial intelligence, intelligent manufacturing, and a unified platform that supports flexible deployment and expansion for a variety of logistics use cases.
image: https://www.neolix.ai/image/og/og-default.jpg
layout: provider
modified: '2026-12-14'
name: Neolix AI
nav: Providers
network: true
overview: Neolix AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Delivery, AI Robotics, Logistics, and Transportation.
random_paper: 22
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 9.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neolix AI Domain Security
  slug: neolix-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neolix-ai
tags:
- Company
- Autonomous Delivery
- AI Robotics
- Logistics
- Transportation
website: https://www.neolix.ai
---
