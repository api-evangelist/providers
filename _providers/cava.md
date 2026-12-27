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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cava/security/cava-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cava-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://cava.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/cava/security/cava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cava-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cava.com/
- group: other
  title: ''
  type: Locations
  url: https://cava.com/locations
- group: operate
  title: ''
  type: Support
  url: https://support.cava.com/
- group: start
  title: ''
  type: SignUp
  url: https://cava.com/rewards
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cava.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cava.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://cava.com/news
- group: company
  title: ''
  type: News
  url: https://cava.com/news
- group: company
  title: ''
  type: Investors
  url: https://investor.cava.com/overview/default.aspx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cavagrill
- group: company
  title: ''
  type: Careers
  url: https://cava.com/careers
- group: other
  title: ''
  type: Sustainability
  url: https://cava.com/sustainability
- group: agent
  href: https://artifacts.apis.io/cava/llms/cava-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cava-llms.txt
- group: agent
  href: https://artifacts.apis.io/cava/well-known/cava-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cava-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cava/well-known/cava-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cava-security.txt
- group: commercial
  href: https://artifacts.apis.io/cava/terms/cava-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cava-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cava/eligibility/cava-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cava-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cava/ai-preferences/cava-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cava-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cava/data-license/cava-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cava-data-license.yml
created: '2026-08-02'
description: 'CAVA Group, Inc. (NYSE: CAVA) is a Washington, D.C.-headquartered Mediterranean fast-casual restaurant company that operates the CAVA brand, serving customizable bowls, pitas, salads and sides built on house-made dips, spreads and dressings. Alongside its restaurants CAVA runs a consumer packaged goods line sold in grocery stores, a digital ordering and delivery channel, a catering business at catering.cava.com, and the CAVA Rewards loyalty program delivered through its iOS and Android apps. The company listed on the New York Stock Exchange in June 2023 and reports an in-house technology program — CavaCore, its data platform, and CAVA Current, a restaurant operating system. CAVA publishes no public developer program, API documentation, or machine-readable API contract; its public machine-readable surface is limited to an RFC 9116 security.txt and a published llms.txt.'
image: https://cava.com/favicon.ico
layout: provider
modified: '2026-08-02'
name: CAVA
nav: Providers
network: true
overview: 'CAVA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Food and Beverage, Fast Casual, and Hospitality.


  CAVA''s developer surface includes support, signup flow, engineering blog, product news, and 18 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 16.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.03
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.0
  provenance: null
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
screenshot: https://apis.io/screenshots/cava/cava-2026-08-07T163134.png
security:
- kind: domain-security
  name: CAVA Domain Security
  slug: cava-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CAVA Vulnerability Disclosure
  slug: cava-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: cava
tags:
- Company
- Restaurant
- Food and Beverage
- Fast Casual
- Hospitality
- Consumer
- Loyalty
- Catering
- Retail
- Mediterranean
website: https://cava.com/
---
