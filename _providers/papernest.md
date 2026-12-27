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
- group: company
  title: ''
  type: Website
  url: https://www.papernest.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.papernest.com/welcome/
- group: start
  title: ''
  type: Login
  url: https://app.papernest.com/home/
- group: operate
  title: ''
  type: Support
  url: https://support.papernest.com/
- group: company
  title: ''
  type: Blog
  url: https://www.papernest.com/blog-papernest/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.papernest.com/mentions-legales/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.papernest.com/politique-de-confidentialite/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/papernest
- group: auth
  href: https://artifacts.apis.io/papernest/security/papernest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papernest-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/papernest/llms/papernest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/papernest-llms.txt
created: '2026-07-17'
description: Papernest is a French technology company, founded in 2015 and headquartered in Paris, that provides a digital platform for managing, switching, and cancelling household subscriptions — energy, telecom and internet, mobile plans, and home insurance — through a single interface. Built around the moment people move home, the service is free to end users and monetized through commissions from supplier partners across France, Spain, Italy, and the UK, having helped more than 3 million customers. Papernest does not publish a public developer API; it runs a private B2B partner integration program and maintains an official GitHub organization of archived open-source utilities.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/papernest.png
layout: provider
modified: '2026-07-20'
name: Papernest
nav: Providers
network: true
overview: 'Papernest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Subscription Management, Energy, and Telecommunications.


  Papernest''s developer surface includes signup flow, support, engineering blog, and 7 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/papernest/papernest-2026-08-07T191347.png
security:
- kind: domain-security
  name: Papernest Domain Security
  slug: papernest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: papernest
tags:
- Company
- Financial Services
- Subscription Management
- Energy
- Telecommunications
- Insurance
- Home Services
- Consumer
- France
website: https://www.papernest.com/
---
