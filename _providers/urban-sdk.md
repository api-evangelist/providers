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
  href: https://artifacts.apis.io/urban-sdk/security/urban-sdk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urban-sdk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://urbansdk.com/
- group: operate
  title: ''
  type: Support
  url: https://help.urbansdk.com/support
- group: company
  title: ''
  type: Blog
  url: https://urbansdk.com/content/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://urbansdk.com/pricing-free-trial
- group: start
  title: ''
  type: SignUp
  url: https://urbansdk.com/pricing-free-trial
- group: start
  title: ''
  type: Login
  url: https://portal.urbansdk.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://urbansdk.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://urbansdk.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbansdk
- group: agent
  href: https://artifacts.apis.io/urban-sdk/llms/urban-sdk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urban-sdk-llms.txt
- group: commercial
  href: https://artifacts.apis.io/urban-sdk/terms/urban-sdk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urban-sdk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urban-sdk/privacy/urban-sdk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urban-sdk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urban-sdk/eligibility/urban-sdk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urban-sdk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/urban-sdk/data-license/urban-sdk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/urban-sdk-data-license.yml
created: '2026-07-17'
description: Urban SDK is a geospatial AI and data analytics company serving the public sector, delivering hourly road-speed and traffic data, analytics, and AI tools that help cities, counties, and transportation agencies prioritize issues, pinpoint trends, and act on traffic management, public safety, emergency response, and infrastructure planning. A Techstars portfolio company based in Jacksonville, Florida, Urban SDK delivers its data through a web platform and automated Workflows reports rather than a public API, and currently publishes no developer documentation or client SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/urban-sdk.png
layout: provider
modified: '2026-07-21'
name: Urban SDK
nav: Providers
network: true
overview: 'Urban SDK is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Traffic, Geospatial, and Government.


  Urban SDK''s developer surface includes support, engineering blog, pricing, signup flow, and 11 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.3
      score: 10.7
      weight: 0.15
    base: 17.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.95
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urban-sdk/urban-sdk-2026-09-02T165154.png
security:
- kind: domain-security
  name: Urban SDK Domain Security
  slug: urban-sdk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urban-sdk
tags:
- Company
- Transportation
- Traffic
- Geospatial
- Government
- Data Analytics
- Public Safety
- Smart Cities
website: https://urbansdk.com/
---
