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
- description: API reference for Servana's marketplace platform
  name: Servana API
  slug: servana-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/servana-ai/llms/servana-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servana-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/servana-ai/hosts/servana-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servana-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/servana-ai/vendors/servana-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servana-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://servana.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servana.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://servana.ai/blog
- group: auth
  href: https://artifacts.apis.io/servana-ai/security/servana-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servana-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servana.ai/
created: '2026-11-24'
description: Servana provides a free, AI‑enhanced marketplace that connects local service professionals such as cleaners, organizers, handymen, and photographers with customers. Vendors create a custom booking page, receive leads directly, and can communicate via an AI chat powered by models like ChatGPT or Claude. The platform is currently free during launch, with pricing to be announced later. It aims to give vendors control, fair pricing, and direct payments without platform fees.
image: https://servana.ai/opengraph-image?5d7e8767974f0b16
layout: provider
modified: '2026-11-24'
name: Servana
nav: Providers
network: true
overview: 'Servana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Artificial Intelligence, Local Services, Booking, and Free.


  Servana''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Servana Domain Security
  slug: servana-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: servana-ai
tags:
- Marketplace
- Artificial Intelligence
- Local Services
- Booking
- Free
website: https://servana.ai/
---
