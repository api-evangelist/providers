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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://nthcycle.com/
- group: company
  title: ''
  type: Blog
  url: https://nthcycle.com/newsroom
- group: operate
  title: ''
  type: Support
  url: https://nthcycle.com/contact
- group: company
  title: ''
  type: Careers
  url: https://nthcycle.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nthcycle.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nthcycle.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NthCycle
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/nthcycle
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/channel/UCC9SWrGp_ME0Z5wfI95xDjg
- group: auth
  href: https://artifacts.apis.io/nth-cycle/security/nth-cycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nth-cycle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nth-cycle/llms/nth-cycle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nth-cycle-llms.txt
- group: commercial
  href: https://artifacts.apis.io/nth-cycle/terms/nth-cycle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nth-cycle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nth-cycle/privacy/nth-cycle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nth-cycle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nth-cycle/eligibility/nth-cycle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nth-cycle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nth-cycle/ai-preferences/nth-cycle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nth-cycle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nth-cycle/data-license/nth-cycle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nth-cycle-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: Nth Cycle refines physical metal — its product is nickel, cobalt, copper and rare earth output from the OYSTER electro-extraction system — and its entire web presence is a 16-page Framer marketing site whose sitemap contains no developer, docs or API page; no api./docs./developer./app. subdomain resolves in DNS, and the company GitHub organization publishes zero public repositories.
  evidence:
  - status: 200
    url: https://nthcycle.com/sitemap.xml
  - status: 404
    url: https://nthcycle.com/openapi.json
  - status: 404
    url: https://nthcycle.com/.well-known/agent-card.json
  - status: 200
    url: https://api.github.com/orgs/NthCycle/repos
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Nth Cycle is a critical mineral refining company headquartered in Beverly, Massachusetts, that recovers production-grade nickel, cobalt, copper and rare earth elements from mined ore, low-grade tailings and recycled industrial scrap. Its patented OYSTER platform uses electro-extraction — an alternative to conventional hydrometallurgy and pyrometallurgy that combines electrochemistry, filtration and chemical precipitation into a single continuous, closed-loop architecture — to deliver modular refining at roughly 70% lower capital intensity, 75% less waste, and economic viability at 5-10x smaller scale than a centralized refinery. Systems install inside existing buildings and can be deployed in as little as two years including permitting, under licensing, build-own-operate tolling, or multi-feedstock off-take models. The company operates the first domestic commercial-scale nickel and cobalt scrap refining system in Fairfield, Ohio, holds a $1.1 billion offtake agreement with Trafigura,
  was selected by the U.S. Department of Energy for award negotiations of up to $100 million toward a new critical mineral refining facility, and has announced a NYSE listing via business combination with Kensington Capital Acquisition Corp. VI. Enrichment probing on 2026-08-26 found no public developer API, OpenAPI/Swagger/GraphQL/AsyncAPI contract, developer portal, SDK or package-registry entry, CLI, MCP server, A2A agent card, gRPC/Protobuf or WSDL contract, webhook surface, or served /.well-known document — Nth Cycle is a materials refining company, not an API provider.
image: https://framerusercontent.com/assets/GgNzafIFFdvzcB762fj4xDBs20.jpg
layout: provider
modified: '2026-08-26'
name: Nth Cycle
nav: Providers
network: true
overview: 'Nth Cycle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Critical Minerals, Mining, Recycling, and Battery Materials.


  Nth Cycle''s developer surface includes engineering blog, support, YouTube channel, and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 12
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
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nth-cycle/nth-cycle-2026-09-02T150815.png
security:
- kind: domain-security
  name: Nth Cycle Domain Security
  slug: nth-cycle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nth-cycle
tags:
- Company
- Critical Minerals
- Mining
- Recycling
- Battery Materials
- Rare Earth Elements
- Copper
- Advanced Manufacturing
- Clean Energy
- Industrial
website: https://nthcycle.com/
---
