---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/goose/plans/goose-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/goose-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/goose/hosts/goose-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goose-hosts.yml
- group: build
  href: https://artifacts.apis.io/goose/integrations/goose-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/goose-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/goose/vendors/goose-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goose-vendors.yml
- group: auth
  href: https://artifacts.apis.io/goose/security/goose-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goose-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goose.pet/
- group: docs
  title: Pet Care Business Guides
  type: Documentation
  url: https://www.goose.pet/guides
- group: company
  title: ''
  type: Blog
  url: https://www.goose.pet/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.goose.pet/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.goose.pet/pricing
- group: build
  title: ''
  type: Integrations
  url: https://www.goose.pet/features/integrations
- group: start
  title: ''
  type: Login
  url: https://app.goose.pet/v2/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goose.pet/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goose.pet/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goosepet/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/poweredbygoose/
- group: company
  title: ''
  type: Facebook
  url: http://www.facebook.com/goose.pet
created: '2026-12-16'
description: 'Goose (goose.pet) builds pet care business software: an AI-powered operating system for boarding, daycare, grooming, training, kennel and veterinary businesses that covers booking, customer communication, payments and revenue management, helping operators deliver better customer experiences and earn more revenue per customer. Based in Chicago, Goose raised a seed round in 2025 from investors including B Capital and First Round Capital. No public developer API, API reference or developer portal is advertised on its website; the customer application lives at app.goose.pet.'
image: https://cdn.prod.website-files.com/63500ca8793a8b2e35302335/677fd153f27550a506e8fc39_b248eea12a516c0b0f5fb97530fd281f_goose-og-image.webp
layout: provider
modified: '2026-12-16'
name: Goose
nav: Providers
network: true
overview: 'Goose is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Care, Pet Boarding, Dog Daycare, and Grooming.


  Goose''s developer surface includes documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Goose Plans Pricing
  plan_count: 3
  slug: goose-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.8
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: derived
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
  name: Goose Domain Security
  slug: goose-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goose
tags:
- Company
- Pet Care
- Pet Boarding
- Dog Daycare
- Grooming
- Veterinary
- Booking
- Software-as-a-Service
website: https://www.goose.pet/
---
