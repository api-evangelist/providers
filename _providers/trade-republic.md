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
- group: company
  title: ''
  type: Website
  url: https://traderepublic.com/
- group: operate
  title: ''
  type: Support
  url: https://traderepublic.com/en-de/support
- group: commercial
  title: ''
  type: Pricing
  url: https://traderepublic.com/en-de/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traderepublic.com/assets/files/Privacy-Website_en-DE.pdf
- group: company
  title: ''
  type: Blog
  url: https://engineering.traderepublic.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/traderepublic
- group: start
  title: ''
  type: Login
  url: https://app.traderepublic.com/login
- group: auth
  title: ''
  type: Security
  url: https://traderepublic.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/trade-republic/well-known/trade-republic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trade-republic-security.txt
- group: agent
  href: https://artifacts.apis.io/trade-republic/well-known/trade-republic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trade-republic-well-known.yml
- group: auth
  href: https://artifacts.apis.io/trade-republic/security/trade-republic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trade-republic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trade-republic/security/trade-republic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trade-republic-domain-security.yml
- group: build
  href: https://artifacts.apis.io/trade-republic/packages/trade-republic-packages.yml
  title: ''
  type: Packages
  url: packages/trade-republic-packages.yml
- group: agent
  href: https://artifacts.apis.io/trade-republic/llms/trade-republic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trade-republic-llms.txt
- group: other
  href: https://artifacts.apis.io/trade-republic/privacy/trade-republic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trade-republic-privacy-policy.yml
created: '2026-07-17'
description: Trade Republic is a Berlin-based digital bank and Europe's largest savings platform, offering commission-optimized trading of stocks, ETFs, derivatives, and crypto, ETF and stock savings plans, interest on uninvested cash, and a Visa card. Trade Republic Bank GmbH holds a full German banking license and serves customers across European markets. The company publishes no public developer API, API documentation, or first-party SDKs — its mobile and web apps run on a private WebSocket-based backend (api.traderepublic.com) that a community ecosystem of unofficial clients has grown around.
image: https://images.ctfassets.net/vkizfq3pbtzc/1qZ98P57qw3kjUMS6D3PQD/6ffe45ffdf5ece2c750995c3d3b4d6b1/HomepageTR_Thumbnail_medium.jpg
layout: provider
modified: '2026-07-21'
name: Trade Republic
nav: Providers
network: true
overview: 'Trade Republic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fintech, Trading, and Investing.


  Trade Republic''s developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 20.4
      score: 13.8
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trade-republic/trade-republic-2026-10-11T193945.png
security:
- kind: domain-security
  name: Trade Republic Domain Security
  slug: trade-republic-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Trade Republic Vulnerability Disclosure
  slug: trade-republic-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trade-republic
tags:
- Company
- Consumer
- Fintech
- Trading
- Investing
- Banking
- Savings
- Brokerage
- Europe
website: https://traderepublic.com/
---
