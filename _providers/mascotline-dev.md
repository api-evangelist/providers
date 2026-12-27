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
  href: https://artifacts.apis.io/mascotline-dev/llms/mascotline-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mascotline-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/mascotline-dev/well-known/mascotline-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mascotline-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/mascotline-dev/hosts/mascotline-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mascotline-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/mascotline-dev/vendors/mascotline-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mascotline-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mascotline-dev/security/mascotline-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mascotline-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mascotline.dev/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mascotline.dev/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://mascotline.dev/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mascotline.dev/terms.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.mascotline.dev/api/mcp
  - status: 200
    url: https://mascotline.dev/
  reason: partner-login
  state: gated
created: '2026-11-18'
description: Mascotline provides a platform that lets indie founders lock their mascot’s visual identity and generate new scenes that maintain brand consistency. The service ensures that mascot assets stay on‑brand across updates, offering drift detection and easy rendering of new variations. It aims to simplify brand management for small teams while delivering a consistent character experience across products and marketing materials.
image: https://mascotline.dev/og-card.png?v=70e3275bd9
layout: provider
modified: '2026-11-18'
name: Mascotline
nav: Providers
network: true
overview: 'Mascotline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Branding, Software-as-a-Service, Indie, Design, and Mascot.


  Mascotline''s developer surface includes support and 8 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mascotline-dev/mascotline-dev-2026-12-08T230247.png
security:
- kind: domain-security
  name: Mascotline Domain Security
  slug: mascotline-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mascotline-dev
tags:
- Branding
- Software-as-a-Service
- Indie
- Design
- Mascot
website: https://mascotline.dev/
---
