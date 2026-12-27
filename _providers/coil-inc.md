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
- description: API for Coil interactive storytelling platform
  name: Coil API
  slug: coil-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/coil-inc/hosts/coil-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coil-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/coil-inc/vendors/coil-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coil-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trycoil.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trycoil.com/privacy
- group: auth
  href: https://artifacts.apis.io/coil-inc/security/coil-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coil-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.trycoil.com
coverage:
  checked: '2026-12-14'
  detail: The main website returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: http://www.trycoil.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Coil is a platform for interactive storytelling, offering subscription-based access to a curated library of immersive, choose‑your‑own‑adventure style media. Users engage with deeply personal narratives where choices shape outcomes, blending audio, visual, and text experiences. The service targets creators and audiences seeking innovative, subscription‑driven content delivery.
layout: provider
modified: '2026-12-14'
name: coil inc.
nav: Providers
network: true
overview: coil inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Interactive Stories, Media Platform, Subscription Service, and Creative Content.
random_paper: 22
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: coil inc. Domain Security
  slug: coil-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: coil-inc
tags:
- Company
- Interactive Stories
- Media Platform
- Subscription Service
- Creative Content
website: http://www.trycoil.com
---
