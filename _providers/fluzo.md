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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fluzo/well-known/fluzo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluzo-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluzo/hosts/fluzo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fluzo-hosts.yml
- group: other
  href: https://artifacts.apis.io/fluzo/vendors/fluzo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fluzo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fluzo.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fluzo.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://fluzo.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/fluzo/security/fluzo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluzo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluzo.com
- group: commercial
  href: https://artifacts.apis.io/fluzo/terms/fluzo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fluzo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fluzo/privacy/fluzo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fluzo-privacy-policy.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://dashboard.fluzo.com/mcp
  - status: 401
    url: https://desk.fluzo.com/mcp
  - status: 200
    url: https://fluzo.com
  reason: partner-login
  state: gated
created: '2026-10-21'
description: Fluzo provides a cross‑media measurement platform that captures real exposure across TV, CTV, YouTube, audio, OOH and digital channels. It delivers deduplicated reach and frequency data, brand‑lift, digital behaviour and footfall insights for advertisers, agencies and media platforms, enabling them to assess ROI and optimise media spend.
image: https://fluzo.com/cms-assets/image-e807cffb8a1a72aa7d00fbf0711b6589de31078e-1200x630-png&w=1200&q=85.webp
layout: provider
modified: '2026-10-21'
name: Fluzo
nav: Providers
network: true
overview: 'Fluzo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising Measurement, Media Analytics, Brand Lift, and Reach & Frequency.


  Fluzo''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fluzo Domain Security
  slug: fluzo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fluzo
tags:
- Advertising Measurement
- Media Analytics
- Brand Lift
- Reach & Frequency
website: https://fluzo.com
---
