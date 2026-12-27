---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:No Public API
  - description
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pic-time/security/pic-time-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pic-time-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pic-time/security/pic-time-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pic-time-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pic-time-ltd
- group: company
  title: ''
  type: Website
  url: https://www.pic-time.com/
- group: commercial
  href: https://artifacts.apis.io/pic-time/plans/pic-time-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pic-time-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.pic-time.com/feed/
created: '2026-07-04'
description: Pic-Time is an online gallery, proofing, and print-sales delivery platform for professional photographers - client galleries, slideshows, an integrated print store, and studio-management integrations. Pic-Time does not publish a public developer API, API reference, or OpenAPI specification. Automation is limited to a Zapier integration (three triggers - New Gallery Visitor, New Order Placed, Main Client Gallery Invite Sent - and one action, Create New Gallery) plus private, bilaterally-arranged partner integrations (HoneyBook, Studio Ninja, Light Blue, StyleCloud, the Pic-Time Connect WordPress plugin) that are not documented for third-party developers. No API keys, endpoints, or SDKs are published for general developer use.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pic-time.png
layout: provider
modified: '2026-07-04'
name: Pic-Time
nav: Providers
network: true
overview: 'Pic-Time is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Photography, Client Galleries, Photo Proofing, Print Sales, and Photo Delivery.


  Pic-Time''s developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Pic-Time Plans Pricing
  plan_count: 4
  slug: pic-time-plans-pricing
random_paper: 32
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 7.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pic-time/pic-time-2026-09-02T151214.png
security:
- kind: domain-security
  name: Pic-Time Domain Security
  slug: pic-time-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pic-Time Vulnerability Disclosure
  slug: pic-time-vulnerability-disclosure
  summary_line: no policy recorded
slug: pic-time
tags:
- Photography
- Client Galleries
- Photo Proofing
- Print Sales
- Photo Delivery
website: https://www.pic-time.com/
---
