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
- group: auth
  href: https://artifacts.apis.io/clutch-canada/security/clutch-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clutch-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clutch.ca
- group: company
  title: ''
  type: Blog
  url: https://www.clutch.ca/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clutchcanada
- group: operate
  title: ''
  type: Support
  url: https://www.clutch.ca/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.clutch.ca/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clutch.ca/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clutch.ca/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.clutch.ca/about
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/clutch
- group: commercial
  href: https://artifacts.apis.io/clutch-canada/terms/clutch-canada-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clutch-canada-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clutch-canada/privacy/clutch-canada-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clutch-canada-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clutch-canada/eligibility/clutch-canada-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clutch-canada-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clutch-canada/data-license/clutch-canada-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clutch-canada-data-license.yml
coverage:
  checked: '2026-08-09'
  detail: Clutch sells cars, not software — its only API host, api.clutch.ca, answers 403 Forbidden to every path including a nonsense control path, and www.clutch.ca has no developer portal at all (/developers and /api return the same 11,345-byte React shell as a random control URL), so there is no public developer program to document.
  evidence:
  - status: 403
    url: https://api.clutch.ca/v1
  - status: 403
    url: https://api.clutch.ca/zzz-control-9987
  - status: 200
    url: https://www.clutch.ca/developers
  - status: 404
    url: https://www.clutch.ca/llms.txt
  - status: 404
    url: https://www.clutch.ca/.well-known/agent-card.json
  - status: 404
    url: https://strapi.clutch.ca/documentation/v1.0.0/full_documentation.json
  reason: no-developer-program
  state: none
created: '2026-08-09'
description: 'Clutch is a Toronto-headquartered, vertically integrated online used-car retailer serving Canadian drivers. Unlike marketplace models that broker to third-party dealers, Clutch owns its own inventory and runs an end-to-end e-commerce purchase flow at clutch.ca: browsing reconditioned pre-owned vehicles, auto financing and a loan calculator, trade-in and sell-my-car offers, protection plans, insurance, and home delivery, backed by a 10-day money-back guarantee. It operates across Ontario, Nova Scotia, New Brunswick and Prince Edward Island. Clutch is a consumer retail business rather than an API vendor: its software is shipped as an end-user web application, and it publishes no public developer program, API reference, or machine-readable specification.'
image: https://www.clutch.ca/icons/android-chrome-512x512.png
layout: provider
modified: '2026-08-09'
name: Clutch Canada
nav: Providers
network: true
overview: 'Clutch Canada is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, E-Commerce, Used Cars, and Auto Financing.


  Clutch Canada''s developer surface includes engineering blog, support, FAQ, and 11 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.14
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.1
  provenance: null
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
screenshot: https://apis.io/screenshots/clutch-canada/clutch-canada-2026-09-02T145115.png
security:
- kind: domain-security
  name: Clutch Canada Domain Security
  slug: clutch-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clutch-canada
tags:
- Company
- Automotive
- E-Commerce
- Used Cars
- Auto Financing
- Retail
- Canada
- Consumer
website: https://www.clutch.ca
---
