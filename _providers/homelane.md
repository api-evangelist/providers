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
  href: https://artifacts.apis.io/homelane/hosts/homelane-hosts.yml
  title: ''
  type: Hosts
  url: hosts/homelane-hosts.yml
- group: other
  href: https://artifacts.apis.io/homelane/vendors/homelane-vendors.yml
  title: ''
  type: Vendors
  url: vendors/homelane-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.homelane.com/security/whitehat
- group: company
  title: ''
  type: Website
  url: https://www.homelane.com
- group: company
  title: ''
  type: Blog
  url: https://www.homelane.com/design-ideas/
- group: operate
  title: ''
  type: Support
  url: https://www.homelane.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.homelane.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.homelane.com/privacypolicy
- group: auth
  href: https://artifacts.apis.io/homelane/security/homelane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homelane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/homelane/llms/homelane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/homelane-llms.txt
- group: commercial
  href: https://artifacts.apis.io/homelane/terms/homelane-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/homelane-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/homelane/privacy/homelane-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/homelane-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/homelane/eligibility/homelane-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/homelane-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/homelane/data-license/homelane-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/homelane-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: HomeLane is a consumer interior design service and does not provide a public developer API.
  evidence:
  - status: 200
    url: https://www.homelane.com
  reason: not-a-software-company
  state: none
created: '2026-07-17'
description: HomeLane is an Indian end-to-end interior design company that delivers customized home interiors — modular kitchens, wardrobes, storage, bedroom, living room, bathroom, and home-office designs — pairing in-house digital design and 3D visualization tools with material selection and professional installation, backed by a 45-day delivery guarantee on end-to-end modular interiors. Founded in Bangalore and backed by Accel, HomeLane operates across major Indian cities through design studios, a franchise/partner network, and a customer mobile app. HomeLane currently exposes no public developer API; this profile tracks its digital, security, and identity surface for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homelane.png
layout: provider
modified: '2026-07-19'
name: HomeLane
nav: Providers
network: true
overview: 'HomeLane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Interior Design, Home Services, and Home Improvement.


  HomeLane''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homelane/homelane-2026-07-25T221341.png
security:
- kind: domain-security
  name: HomeLane Domain Security
  slug: homelane-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homelane
tags:
- Company
- Consumer
- Interior Design
- Home Services
- Home Improvement
- Furniture
- Modular Kitchen
- Retail
- India
website: https://www.homelane.com
---
