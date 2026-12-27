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
  href: https://artifacts.apis.io/limehome/security/limehome-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/limehome-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limehome/security/limehome-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/limehome-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/limehome/security/limehome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limehome-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.limehome.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.limehome.com/en/tech-blog/
- group: operate
  title: ''
  type: Support
  url: https://www.limehome.com/help?lang=en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/limehome
- group: start
  title: ''
  type: Login
  url: https://www.limehome.com/en/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.limehome.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.limehome.com/en/privacy-policy/
- group: build
  href: https://artifacts.apis.io/limehome/packages/limehome-packages.yml
  title: ''
  type: Packages
  url: packages/limehome-packages.yml
- group: agent
  href: https://artifacts.apis.io/limehome/well-known/limehome-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/limehome-well-known.yml
- group: auth
  href: https://artifacts.apis.io/limehome/well-known/limehome-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/limehome-security.txt
- group: agent
  href: https://artifacts.apis.io/limehome/llms/limehome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/limehome-llms.txt
- group: other
  href: https://artifacts.apis.io/limehome/privacy/limehome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/limehome-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/limehome/terms/limehome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/limehome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/limehome/eligibility/limehome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/limehome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/limehome/ai-preferences/limehome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/limehome-ai-preferences.yml
created: '2026-07-17'
description: 'Limehome is a Munich-headquartered digital hospitality operator founded in 2018 that designs, leases and runs fully-equipped design apartments and aparthotels across Europe, from Berlin to Barcelona and Linz to Lecce. The company runs a 100% digital guest journey: guests browse and book units online, receive an access code, and complete check-in and check-out contactlessly with no on-site reception staff. Limehome operates offices in Munich and Madrid with more than 200 employees, is led by CEOs Dr. Josef Vollmayr and Cesar de Sousa Freitas, and is backed by Picus Capital, HV Capital and Lakestar. Revenue comes from direct bookings (fee-free, with a 15% membership discount) alongside a "Lease to Limehome" real-estate partnership model. Limehome runs a production API host at api.limehome.com behind AWS API Gateway, but publishes no public developer portal, documentation or machine-readable specification; that surface is first-party/private. The company does maintain a public
  GitHub organization with a small number of open-source engineering libraries, and an engineering blog.'
image: https://cdn.sanity.io/images/x7iv72nk/production/97cc8c1f97a4a959913d6b75ce965a66f48dda00-1821x1366.jpg
layout: provider
modified: '2026-07-19'
name: Limehome
nav: Providers
network: true
overview: 'Limehome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Hospitality, Travel, and Real Estate.


  Limehome''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.72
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limehome/limehome-2026-07-25T225217.png
security:
- kind: domain-security
  name: Limehome Domain Security
  slug: limehome-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Limehome Vulnerability Disclosure
  slug: limehome-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: limehome
tags:
- Company
- Consumer
- Hospitality
- Travel
- Real Estate
- PropTech
- Short-Term Rental
- Aparthotel
- Germany
- Europe
website: https://www.limehome.com/en/
---
