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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tellandgo-com/llms/tellandgo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tellandgo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tellandgo-com/well-known/tellandgo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tellandgo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tellandgo-com/hosts/tellandgo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tellandgo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tellandgo-com/vendors/tellandgo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tellandgo-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://tellandgo.com/en/press/
- group: auth
  href: https://artifacts.apis.io/tellandgo-com/security/tellandgo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tellandgo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tellandgo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tellandgo.com/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://tellandgo.com/en/developers/docs
- group: operate
  title: ''
  type: Support
  url: https://tellandgo.com/en/help
- group: commercial
  title: ''
  type: Pricing
  url: https://tellandgo.com/en/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tellandgo.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tellandgo.com/en/privacy
created: '2026-11-26'
description: Tell & Go is an AI‑powered luxury travel concierge platform that helps discerning travelers discover and book niche high‑end properties worldwide. Founded by hospitality veteran Anne and tech leader Muchi, the service combines deep industry expertise with advanced technology to surface personalized stays, from infinity‑pool villas to boutique hotels, saving users hours of research. The platform offers curated offers, destination guides, and a dedicated concierge chat to streamline planning and booking for premium travel experiences.
image: https://tellandgo.com/images/hero/aerial_overwater_villas_maldives-1920.jpg
layout: provider
modified: '2026-11-26'
name: Tell & Go
nav: Providers
network: true
overview: 'Tell & Go is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Luxury, Concierge, and Artificial Intelligence.


  Tell & Go''s developer surface includes documentation, support, pricing, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 16.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tell & Go Domain Security
  slug: tellandgo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tellandgo-com
tags:
- Company
- Travel
- Luxury
- Concierge
- Artificial Intelligence
website: https://tellandgo.com/
---
