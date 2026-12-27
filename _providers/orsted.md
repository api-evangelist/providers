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
- description: Ørsted provides digital services for offshore wind data and analytics.
  name: Orsted API
  slug: orsted-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/orsted/hosts/orsted-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orsted-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orsted.com/en/offshore-wind/offshore-wind-data/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://orsted.com/en/media/news/sign-up-for-news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orsted.com/en/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://orsted.com/en/investors/news
- group: other
  title: ''
  type: Leadership
  url: https://orsted.com/en/about-us/our-organisation/management
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Orsted
- group: auth
  href: https://artifacts.apis.io/orsted/security/orsted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orsted-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orsted.com
- group: commercial
  href: https://artifacts.apis.io/orsted/terms/orsted-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orsted-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orsted/privacy/orsted-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orsted-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orsted/eligibility/orsted-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orsted-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/orsted/data-license/orsted-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orsted-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discovered on orsted.com or api.orsted.com.
  evidence:
  - status: 200
    url: https://orsted.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-13'
description: Ørsted is a global leader in offshore renewable energy, developing, constructing and operating offshore wind farms, as well as providing onshore wind, solar, bioenergy and energy trading solutions. The company focuses on sustainable energy transition, delivering clean power to customers worldwide while driving innovation in digital trading and analytics. Ørsted’s portfolio includes large-scale offshore wind projects across Europe, the United States and Asia, and it actively invests in new technologies to reduce carbon emissions and support a greener future.
image: https://cdn.orsted.com/-/media/www/images/corp/some-images/gtf-office-flags.jpg?rev=247991a4dada461caaeae8ffad71bc9e&extension=webp&hash=8991FFDF71C6C00805927A92D77D817C
layout: provider
modified: '2026-10-13'
name: Orsted
nav: Providers
network: true
overview: 'Orsted is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Renewables, Offshore Wind, Sustainability, and Denmark.


  Orsted''s developer surface includes signup flow and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.29
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - denmark
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/orsted/orsted-2026-11-03T140738.png
security:
- kind: domain-security
  name: Orsted Domain Security
  slug: orsted-domain-security
  summary_line: TLSv1.2 · DNSSEC · DMARC
slug: orsted
tags:
- Energy
- Renewables
- Offshore Wind
- Sustainability
- Denmark
- Company
website: https://orsted.com
---
