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
  href: https://artifacts.apis.io/estateguru/security/estateguru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estateguru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://estateguru.co/
- group: company
  title: ''
  type: Blog
  url: https://estateguru.co/blog/
- group: start
  title: ''
  type: SignUp
  url: https://estateguru.co/get-started/
- group: start
  title: ''
  type: Login
  url: https://auth.estateguru.co/en
- group: operate
  title: ''
  type: Support
  url: https://estateguru.co/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://estateguru.co/user-terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://estateguru.co/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/estateguru
- group: commercial
  href: https://artifacts.apis.io/estateguru/terms/estateguru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/estateguru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/estateguru/privacy/estateguru-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/estateguru-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/estateguru/eligibility/estateguru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/estateguru-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/estateguru/ai-preferences/estateguru-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/estateguru-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/estateguru/data-license/estateguru-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/estateguru-data-license.yml
created: '2026-07-17'
description: Estateguru is a pan-European property-backed crowdfunding and P2P lending platform headquartered in Tallinn, Estonia. Founded in 2013, it connects retail and institutional investors with short-to-medium-term business loans secured by registered mortgages on real estate, operating across Estonia, Latvia, Lithuania, Finland, Germany, Spain and Portugal. The platform has facilitated over EUR 935 million in funding for 150,000+ investors from more than 100 countries and holds an EU ECSPR crowdservice-provider licence. Estateguru operates as a consumer investment product through its website and iOS/Android mobile apps; it publishes no public developer API, OpenAPI definition, SDKs, or agent surface. This profile was added to the API Evangelist network as a portfolio lead of Speedinvest and enriched with its genuinely published company link properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/estateguru.png
layout: provider
modified: '2026-07-19'
name: Estateguru
nav: Providers
network: true
overview: 'Estateguru is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Crowdfunding, P2P Lending, and Fintech.


  Estateguru''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/estateguru/estateguru-2026-07-25T213638.png
security:
- kind: domain-security
  name: Estateguru Domain Security
  slug: estateguru-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: estateguru
tags:
- Company
- Real Estate
- Crowdfunding
- P2P Lending
- Fintech
- Investing
- Property Finance
- Europe
website: https://estateguru.co/
---
