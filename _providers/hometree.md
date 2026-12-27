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
  href: https://artifacts.apis.io/hometree/security/hometree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hometree-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hometree.co.uk/feed/
- group: company
  title: ''
  type: Website
  url: https://www.hometree.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.hometree.co.uk/about-us/
- group: operate
  title: ''
  type: Support
  url: https://www.hometree.co.uk/help-centre/
- group: company
  title: ''
  type: Blog
  url: https://www.hometree.co.uk/blog/
- group: company
  title: ''
  type: Careers
  url: https://www.hometree.co.uk/careers/
- group: start
  title: ''
  type: SignUp
  url: https://checkout.hometree.co.uk/combo-flow
- group: start
  title: ''
  type: Login
  url: https://portal.hometree.co.uk/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hometree.co.uk/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hometree.co.uk/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/hometree/terms/hometree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hometree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hometree/privacy/hometree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hometree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hometree/eligibility/hometree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hometree-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hometree/data-license/hometree-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hometree-data-license.yml
created: '2026-07-17'
description: Hometree is a UK home services and residential energy company offering homeowners and landlords subscription-based boiler and home emergency cover with unlimited repairs and annual maintenance from around £12.95 per month. Its nationwide network of Gas Safe registered engineers handles breakdowns across heating, plumbing, electrics, drainage and gas fires, and the company also arranges boiler installations and green home upgrades such as heat pumps and solar panels. Operating as an insurance distributor and installer across mainland England, Scotland and Wales, Hometree is backed by Anthemis, DN Capital, Barclays, BlackRock, 2150 and Puma Growth Partners.
image: https://www.hometree.co.uk/wp-content/uploads/2024/01/24-7-logo-comparison_800x290px.png
layout: provider
modified: '2026-10-06'
name: Hometree
nav: Providers
network: true
overview: 'Hometree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Residential Energy, Insurance, and Boiler Cover.


  Hometree''s developer surface includes support, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 9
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
    operational_transparency: 0.0
  previous_composite: 11.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hometree/hometree-2026-07-25T221349.png
security:
- kind: domain-security
  name: Hometree Domain Security
  slug: hometree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hometree
tags:
- Company
- Home Services
- Residential Energy
- Insurance
- Boiler Cover
- Home Emergency
- Heat Pumps
- Solar
- Property
- Subscription
website: https://www.hometree.co.uk/
---
