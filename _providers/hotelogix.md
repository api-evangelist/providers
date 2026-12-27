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
- group: auth
  href: https://artifacts.apis.io/hotelogix/security/hotelogix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hotelogix-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hotelogix.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hotelogix.net
- group: docs
  title: ''
  type: WebAPIDocumentation
  url: https://developer.hotelogix.net/out/hapi/wb/
- group: docs
  title: ''
  type: AdminAPIDocumentation
  url: https://developer.hotelogix.net/out/hapi/ad/
- group: docs
  title: ''
  type: FrontdeskAPIDocumentation
  url: https://developer.hotelogix.net/out/hapi/fd/
- group: other
  title: ''
  type: Marketplace
  url: https://www.hotelogix.com/partner
- group: build
  title: ''
  type: Integrations
  url: https://www.hotelogix.com/integrations.php
- group: other
  title: ''
  type: Features
  url: https://www.hotelogix.com/features.php
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hotelogix.com/pricing.php
- group: company
  title: ''
  type: Blog
  url: https://blog.hotelogix.com
- group: operate
  title: ''
  type: Support
  url: https://www.hotelogix.com/support.php
- group: company
  title: ''
  type: About
  url: https://www.hotelogix.com/about-us.php
- group: operate
  title: ''
  type: Contact
  url: https://www.hotelogix.com/contact-us.php
- group: company
  title: ''
  type: Careers
  url: https://www.hotelogix.com/careers.php
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hotelogix
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hotelogix
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Hotelogix
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/Hotelogix
created: '2026-05-25'
description: Hotelogix is a cloud-based hotel property management system (PMS) headquartered in Noida, India, serving more than 12,000 independent hotels, groups, chains, and resorts across 100+ countries since 2008. The platform provides front desk management, reservations, point-of-sale, housekeeping, revenue management, multi-property and group management, a web booking engine, a guest service mobile app, and an integrated channel manager that distributes inventory to OTAs and GDS. Hotelogix exposes a partner Web API (HAPI) at developer.hotelogix.net that uses XML POST over HTTP rather than REST/JSON, enabling channel managers, payment gateways, accounting systems, CRMs, loyalty programs, door locks, ID scanners, and in-room devices to integrate with the PMS. Documentation is split into Web (booking engine), Admin, and Frontdesk surfaces. There is no public OpenAPI specification, no public SDK, and no public GitHub org content; partner access and credentials are granted on request through
  the Hotelogix support and partnership teams. Revenue model is SaaS subscriptions per hotel/room along with an integration marketplace ecosystem.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hotelogix.png
layout: provider
modified: '2026-05-25'
name: Hotelogix
nav: Providers
network: true
overview: 'Hotelogix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hospitality, Hotels, Property Management System, PMS, and Cloud PMS.


  Hotelogix''s developer surface includes pricing, engineering blog, support, YouTube channel, and 15 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hotelogix/hotelogix-2026-06-20T182847.png
security:
- kind: domain-security
  name: Hotelogix Domain Security
  slug: hotelogix-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hotelogix
tags:
- Hospitality
- Hotels
- Property Management System
- PMS
- Cloud PMS
- Hotel Software
- Channel Manager
- Booking Engine
- Reservations
- Front Desk
- Point-of-Sale
- Housekeeping
- Revenue Management
- OTA
- GDS
- Travel
- India
website: https://www.hotelogix.com
---
