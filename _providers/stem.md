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
  type: Blog
  url: https://stemai.vc/blog/
- group: auth
  href: https://artifacts.apis.io/stem/security/stem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stem-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stemai.vc/
- group: start
  title: ''
  type: SignUp
  url: https://stemai.vc/apply
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/stem-ai_stock/
coverage:
  checked: '2026-08-05'
  detail: StemAI is an accelerator and early-stage fund (Stem AI SAS, Paris) that writes $250k SAFEs into LLM-product founders; stemai.vc is a four-page Gatsby brochure site whose only interactive surface is an Airtable application form, so there is no product and nothing to expose as an API.
  evidence:
  - status: 200
    url: https://stemai.vc/
  - status: 404
    url: https://stemai.vc/openapi.json
  - status: 404
    url: https://stemai.vc/.well-known/agent-card.json
  - status: 404
    url: https://stemai.vc/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: StemAI (Stem AI SAS) is a Paris-based accelerator and early-stage investment program for founders building LLM-powered products. Its stated thesis is that large language models are already capable enough to build great products today, so the program backs product and user experience rather than research breakthroughs. Each accepted company receives a $250,000 SAFE investment, $350,000 in partner cloud credits, recurring checkpoints with AI advisors, help accessing follow-on funding, and a founder summit hosted in Paris. The program is led by Nicolas Granatino, with a board that includes Mehdi Ghissassi (AI71) and Severine Gregoire (Zebox Ventures), and advisors in residence drawn from Hugging Face, Datadog, InstaDeep, Dust, Photoroom, Helsing, Nabla, QuantHouse and Parrot. StemAI is a private company whose shares are quoted on the secondary markets (Forge, Hiive, EquityZen). It publishes no API, SDK, developer portal or machine-readable specification of any kind.
image: https://stemai.vc/icons/icon-512x512.png
layout: provider
modified: '2026-10-06'
name: Stem AI
nav: Providers
network: true
overview: 'Stem AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture Capital, Accelerator, Artificial Intelligence, and LLM.


  Stem AI''s developer surface includes engineering blog, signup flow, and 3 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.29
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stem/stem-2026-09-02T160839.png
security:
- kind: domain-security
  name: Stem AI Domain Security
  slug: stem-domain-security
  summary_line: TLSv1.3
slug: stem
tags:
- Company
- Venture Capital
- Accelerator
- Artificial Intelligence
- LLM
- Startups
- France
- Investment
website: https://stemai.vc/
---
