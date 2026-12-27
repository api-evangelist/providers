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
- description: Nakedinsurance provides digital insurance services; API reference is not publicly available.
  name: Nakedinsurance API
  slug: nakedinsurance-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/nakedinsurance/llms/nakedinsurance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nakedinsurance-llms.txt
- group: other
  href: https://artifacts.apis.io/nakedinsurance/hosts/nakedinsurance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nakedinsurance-hosts.yml
- group: other
  href: https://artifacts.apis.io/nakedinsurance/vendors/nakedinsurance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nakedinsurance-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nakedinsurance/security/nakedinsurance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nakedinsurance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.naked.insure
- group: docs
  title: ''
  type: Documentation
  url: https://docs.naked.insure
- group: company
  title: ''
  type: Blog
  url: https://www.naked.insure/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.naked.insure/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.naked.insure/legal/terms-of-use
created: '2026-12-16'
description: Nakedinsurance provides a digital platform offering car, home, pet, and single-item insurance in South Africa. The service allows users to obtain quotes, purchase policies, and manage claims directly through a mobile app or web interface, emphasizing simplicity, speed, and affordability. It operates under authorisation FSP 48822 and is underwritten by Insurance for your car, home, pets and gadgets, aiming to deliver a seamless insurance experience without callbacks or paperwork.
image: https://www.naked.insure/opengraph-image.jpg?opengraph-image.3--upixixtq5j.jpg?dpl=21aae9a61d571ea54567baff5fc4ea05266ef279
layout: provider
modified: '2026-12-16'
name: Nakedinsurance
nav: Providers
network: true
overview: 'Nakedinsurance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Fintech, South Africa, and Digital Platform.


  Nakedinsurance''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 16.6
      score: 10.4
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.33
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nakedinsurance Domain Security
  slug: nakedinsurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nakedinsurance
tags:
- Insurance
- Fintech
- South Africa
- Digital Platform
website: https://www.naked.insure
---
