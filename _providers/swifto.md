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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Swifto provides a developer API documented at https://dev.swifto.com/ (no machine‑readable spec found).
  name: Swifto API
  slug: swifto-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/swifto/plans/swifto-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/swifto-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/swifto/hosts/swifto-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swifto-hosts.yml
- group: other
  href: https://artifacts.apis.io/swifto/vendors/swifto-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swifto-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swifto.com/articles/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://swifto.com/pricing
- group: start
  title: ''
  type: Login
  url: https://swifto.com/user/login
- group: company
  title: ''
  type: Blog
  url: https://swifto.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.swifto.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Swifto
- group: auth
  href: https://artifacts.apis.io/swifto/security/swifto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swifto-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swifto.com
coverage:
  checked: '2026-12-22'
  detail: Developer portal https://dev.swifto.com/ provides documentation but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://dev.swifto.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-22'
description: Swifto provides dog walking and pet sitting services in major US cities including New York, Miami, and Charlotte. The company connects pet owners with vetted, insured, and bonded caregivers who are background‑checked and experienced with dogs and cats. Swifto’s platform lets users schedule walks, overnight stays, puppy visits, and other pet care services, offering transparent pricing and a mobile app for easy booking. The service emphasizes safety, reliability, and personalized care, hiring only a small percentage of applicants to ensure high quality.
image: http://c5.staticflickr.com/2/1560/24381639724_2e59c9e896_k.jpg
layout: provider
modified: '2026-12-22'
name: Swifto
nav: Providers
network: true
overview: 'Swifto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dog Walking, Pet Sitting, Pet Care, and Mobile App.


  Swifto''s developer surface includes pricing, engineering blog, documentation, and 8 more developer resources.'
plans:
- name: Swifto Plans Pricing
  plan_count: 8
  slug: swifto-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 17.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Swifto Domain Security
  slug: swifto-domain-security
  summary_line: TLSv1.3 · DMARC
slug: swifto
tags:
- Company
- Dog Walking
- Pet Sitting
- Pet Care
- Mobile App
website: https://swifto.com
---
