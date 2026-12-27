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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/biryanibykilo/security/biryanibykilo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/biryanibykilo-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/biryanibykilo/hosts/biryanibykilo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biryanibykilo-hosts.yml
- group: other
  href: https://artifacts.apis.io/biryanibykilo/vendors/biryanibykilo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biryanibykilo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biryanibykilo.com/terms-and-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://biryanibykilo.com/media
- group: company
  title: ''
  type: Blog
  url: https://biryanibykilo.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/biryanibykilo
- group: auth
  href: https://artifacts.apis.io/biryanibykilo/security/biryanibykilo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/biryanibykilo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/biryanibykilo/security/biryanibykilo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biryanibykilo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biryanibykilo.com
- group: commercial
  href: https://artifacts.apis.io/biryanibykilo/terms/biryanibykilo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biryanibykilo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biryanibykilo/eligibility/biryanibykilo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biryanibykilo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biryanibykilo/ai-preferences/biryanibykilo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biryanibykilo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biryanibykilo/data-license/biryanibykilo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biryanibykilo-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Biryanibykilo provides a consumer food ordering website with no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://biryanibykilo.com
  reason: no-developer-program
  state: none
created: '2026-09-28'
description: Biryanibykilo is an Indian online food ordering platform specializing in biryani and related dishes. It offers customers the ability to browse menus, place orders for delivery or pickup, and track order status through its website and mobile apps. The service focuses on a wide variety of regional biryani styles, catering to diverse taste preferences across India.
image: https://biryanibykilo.com/favicon.png
layout: provider
modified: '2026-09-28'
name: Biryanibykilo
nav: Providers
network: true
overview: 'Biryanibykilo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Delivery, Biryani, and India.


  Biryanibykilo''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 11.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biryanibykilo/biryanibykilo-2026-10-11T102355.png
security:
- kind: domain-security
  name: Biryanibykilo Domain Security
  slug: biryanibykilo-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Biryanibykilo Vulnerability Disclosure
  slug: biryanibykilo-vulnerability-disclosure
  summary_line: no policy recorded
slug: biryanibykilo
tags:
- Company
- Food
- Delivery
- Biryani
- India
website: https://biryanibykilo.com
---
