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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/complete-farmer/hosts/complete-farmer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/complete-farmer-hosts.yml
- group: other
  href: https://artifacts.apis.io/complete-farmer/vendors/complete-farmer-vendors.yml
  title: ''
  type: Vendors
  url: vendors/complete-farmer-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.completefarmer.com/newsroom
- group: auth
  href: https://artifacts.apis.io/complete-farmer/security/complete-farmer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complete-farmer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.completefarmer.com/
- group: company
  title: ''
  type: Blog
  url: https://www.completefarmer.com/blogs
- group: company
  title: ''
  type: About
  url: https://www.completefarmer.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.completefarmer.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.completefarmer.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.completefarmer.com/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/complete-farmer/terms/complete-farmer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complete-farmer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complete-farmer/privacy/complete-farmer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complete-farmer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complete-farmer/eligibility/complete-farmer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complete-farmer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/complete-farmer/data-license/complete-farmer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/complete-farmer-data-license.yml
coverage:
  checked: '2026-10-10'
  detail: The provider's website does not expose any developer documentation or API endpoints.
  evidence:
  - status: 200
    url: https://www.completefarmer.com
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Complete Farmer is an agritech platform connecting African farmers, buyers, and vendors through a data‑driven marketplace. It offers tools for growers to access inputs, expert support, and market access, while enabling buyers to source high‑quality produce. The solution aims to reduce fragmentation in African agriculture, improve supply‑chain transparency, and foster sustainable growth across the continent.
image: https://www.completefarmer.com/images/about/CultureAndValues/Hero-1.png
layout: provider
modified: '2026-10-09'
name: Complete Farmer
nav: Providers
network: true
overview: 'Complete Farmer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AgTech, Marketplace, Africa, and Agriculture.


  Complete Farmer''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/complete-farmer/complete-farmer-2026-11-03T125011.png
security:
- kind: domain-security
  name: Complete Farmer Domain Security
  slug: complete-farmer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: complete-farmer
tags:
- Company
- AgTech
- Marketplace
- Africa
- Agriculture
website: https://www.completefarmer.com/
---
