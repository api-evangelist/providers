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
- description: Capsule provides consumer health services; no public machine-readable API discovered.
  name: Capsule API
  slug: capsule-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/capsule-consumer-products-and-services-b2c/security/capsule-consumer-products-and-services-b2c-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/capsule-consumer-products-and-services-b2c-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/capsule-consumer-products-and-services-b2c/hosts/capsule-consumer-products-and-services-b2c-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capsule-consumer-products-and-services-b2c-hosts.yml
- group: other
  href: https://artifacts.apis.io/capsule-consumer-products-and-services-b2c/vendors/capsule-consumer-products-and-services-b2c-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capsule-consumer-products-and-services-b2c-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.capsule.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.capsule.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.capsule.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.capsule.com/onboarding/home
- group: docs
  title: ''
  type: Documentation
  url: https://dev.capsule.com/
- group: auth
  href: https://artifacts.apis.io/capsule-consumer-products-and-services-b2c/security/capsule-consumer-products-and-services-b2c-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/capsule-consumer-products-and-services-b2c-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/capsule-consumer-products-and-services-b2c/security/capsule-consumer-products-and-services-b2c-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capsule-consumer-products-and-services-b2c-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.capsule.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.capsule.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.capsule.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.capsule.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.capsule.com/pricing
coverage:
  checked: '2026-12-13'
  detail: Developer portal at https://dev.capsule.com/ provides no public OpenAPI or other machine‑readable contract despite being accessible.
  evidence:
  - status: 200
    url: https://dev.capsule.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: Capsule is a modern pharmacy service that delivers prescriptions the same day, accepts insurance, and offers pharmacist communication via text. It focuses on a simpler, kinder pharmacy experience, providing a digital platform for ordering, managing medications, and accessing care. The company emphasizes convenience, transparency, and personalized support for patients across the United States.
image: https://production-capsule-assets.s3.amazonaws.com/consumer-web/og_image_logo.png
layout: provider
modified: '2026-12-12'
name: Capsule
nav: Providers
network: true
overview: 'Capsule is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmacy, Healthcare, Prescription Delivery, Telehealth, and Consumer Services.


  Capsule''s developer surface includes engineering blog, getting-started guide, documentation, support, pricing, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.65
      facet: regulatory
      mean: 12.1
      score: 23.1
      weight: 0.15
    base: 19.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.74
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Capsule Domain Security
  slug: capsule-consumer-products-and-services-b2c-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Capsule Vulnerability Disclosure
  slug: capsule-consumer-products-and-services-b2c-vulnerability-disclosure
  summary_line: no policy recorded
slug: capsule-consumer-products-and-services-b2c
tags:
- Pharmacy
- Healthcare
- Prescription Delivery
- Telehealth
- Consumer Services
website: https://www.capsule.com
---
