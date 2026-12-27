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
  href: https://artifacts.apis.io/roofstock/security/roofstock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roofstock-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.roofstock.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.roofstock.com/how-it-works
- group: company
  title: ''
  type: About
  url: https://www.roofstock.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.roofstock.com/learn
- group: start
  title: ''
  type: SignUp
  url: https://www.roofstock.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.roofstock.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.roofstock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.roofstock.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@roofstock.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/roofstock
- group: other
  href: https://artifacts.apis.io/roofstock/privacy/roofstock-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/roofstock-privacy-policy.yml
created: '2026-07-17'
description: Roofstock is a residential real estate investment platform and online marketplace for buying, selling, and managing single-family rental (SFR) homes. It gives individual and institutional investors research, analytics, certified property listings, and end-to-end services spanning acquisitions, property management (Mynd), portfolio accounting software (Stessa), tenant screening (RentPrep), asset management, and dispositions across dozens of U.S. markets. The company reports hundreds of thousands of users and over $10B in transacted volume. Roofstock operates a private web API (api.roofstock.com) and a GraphQL endpoint powering its marketplace applications; it does not currently publish a public developer portal, OpenAPI specification, first-party SDKs, or documented API access. This profile was surfaced as a portfolio company of Lightspeed Venture Partners and SoftBank Vision Fund and enriched from Roofstock's public web surface.
image: https://images.ctfassets.net/6rqe4bgsojj5/5st87lo40nArOwlEKHuu3p/8058f7766ac8555051de93701ef68282/RS_Social_Share.png
layout: provider
modified: '2026-07-21'
name: Roofstock
nav: Providers
network: true
overview: 'Roofstock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Investing, and Single-Family Rental.


  Roofstock''s developer surface includes getting-started guide, engineering blog, signup flow, support, and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.65
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roofstock/roofstock-2026-09-02T154115.png
security:
- kind: domain-security
  name: Roofstock Domain Security
  slug: roofstock-domain-security
  summary_line: TLSv1.3 · DMARC
slug: roofstock
tags:
- Company
- Real Estate
- PropTech
- Investing
- Single-Family Rental
- Marketplace
- Fintech
website: https://www.roofstock.com
---
