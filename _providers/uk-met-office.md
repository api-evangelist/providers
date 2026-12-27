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
  title: ''
  type: Security
  url: https://www.metoffice.gov.uk/about-us/legal/vulnerability-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/uk-met-office/well-known/uk-met-office-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uk-met-office-security.txt
- group: auth
  href: https://artifacts.apis.io/uk-met-office/well-known/uk-met-office-college-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uk-met-office-college-security.txt
- group: agent
  href: https://artifacts.apis.io/uk-met-office/well-known/uk-met-office-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uk-met-office-well-known.yml
- group: other
  href: https://artifacts.apis.io/uk-met-office/hosts/uk-met-office-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uk-met-office-hosts.yml
- group: other
  href: https://artifacts.apis.io/uk-met-office/vendors/uk-met-office-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uk-met-office-vendors.yml
- group: build
  href: https://artifacts.apis.io/uk-met-office/packages/uk-met-office-packages.yml
  title: ''
  type: SDKs
  url: packages/uk-met-office-packages.yml
- group: build
  href: https://artifacts.apis.io/uk-met-office/packages/uk-met-office-packages.yml
  title: ''
  type: Packages
  url: packages/uk-met-office-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metoffice.gov.uk/about-us/governance/public-weather-service/customer-group/terms-of-reference
- group: operate
  title: ''
  type: Support
  url: https://reference.metoffice.gov.uk/ui/help
- group: start
  title: ''
  type: SignUp
  url: https://www.metoffice.gov.uk/policies/registered-content
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metoffice.gov.uk/policies/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metoffice.gov.uk/policies/pricing-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.metoffice.gov.uk/research/news
- group: docs
  title: ''
  type: Documentation
  url: https://weather.metoffice.gov.uk/guides/rss
- group: company
  title: ''
  type: Blog
  url: https://www.metoffice.gov.uk/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MetOffice
- group: auth
  href: https://artifacts.apis.io/uk-met-office/security/uk-met-office-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uk-met-office-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uk-met-office/security/uk-met-office-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uk-met-office-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metoffice.gov.uk/
- group: other
  href: https://artifacts.apis.io/uk-met-office/privacy/uk-met-office-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uk-met-office-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: http://www.metoffice.gov.uk/
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: The UK Met Office is the United Kingdom’s national weather service, providing weather and climate data, forecasts, warnings and scientific research. It offers public weather services, data APIs, and expertise to support businesses, government and the public in understanding and responding to weather and climate change impacts.
image: https://www.metoffice.gov.uk/api/images/file/LoughriggFellLakeDistrictjpg-1280x503.jpg
layout: provider
modified: '2026-10-23'
name: UK Met Office
nav: Providers
network: true
overview: 'UK Met Office is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Weather, Climate, Data, and Forecast.


  UK Met Office''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 20.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/uk-met-office/uk-met-office-2026-11-03T145354.png
security:
- kind: domain-security
  name: UK Met Office Domain Security
  slug: uk-met-office-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UK Met Office Vulnerability Disclosure
  slug: uk-met-office-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: uk-met-office
tags:
- Company
- Weather
- Climate
- Data
- Forecast
website: https://www.metoffice.gov.uk/
---
