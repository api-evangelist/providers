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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.laserlightcomms.com/
- group: company
  title: ''
  type: Blog
  url: https://www.laserlightcomms.com/category/press-release/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.laserlightcomms.com/feed/
- group: other
  title: ''
  type: Insights
  url: https://www.laserlightcomms.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://www.laserlightcomms.com/#contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/laser-light-communications/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/laserlightcomms
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/LaserLightCompanies/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/laser-light-communications_stock/
- group: other
  title: ''
  type: ContentSignal
  url: https://www.laserlightcomms.com/robots.txt
- group: agent
  href: https://artifacts.apis.io/laser-light-communications/llms/laser-light-communications-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/laser-light-communications-llms.txt
- group: auth
  href: https://artifacts.apis.io/laser-light-communications/security/laser-light-communications-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laser-light-communications-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/laser-light-communications/plans/laser-light-communications-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/laser-light-communications-plans-pricing.yml
coverage:
  checked: '2026-08-23'
  detail: Laser Light Communications sells wholesale optical capacity under negotiated enterprise contract and its entire public surface is a four-page WordPress marketing and investor site — the word "API" appears nowhere on it, no api./developer./docs./portal. hostname resolves in DNS, there is no GitHub organization, and the only machine-readable JSON on the domain is the marketing site's stock WordPress core REST API at /wp-json/.
  evidence:
  - status: 200
    url: https://www.laserlightcomms.com/
  - status: 404
    url: https://www.laserlightcomms.com/openapi.json
  - status: 404
    url: https://www.laserlightcomms.com/swagger.json
  - status: 404
    url: https://www.laserlightcomms.com/api-docs
  - status: 404
    url: https://www.laserlightcomms.com/graphql
  - status: 404
    url: https://www.laserlightcomms.com/mcp
  - status: 404
    url: https://www.laserlightcomms.com/llms.txt
  - status: 403
    url: https://www.laserlightcomms.com/.well-known/agent-card.json
  - status: 403
    url: https://www.laserlightcomms.com/.well-known/security.txt
  - status: 200
    url: https://www.laserlightcomms.com/robots.txt
  - status: 200
    url: https://www.laserlightcomms.com/wp-json/
  - status: 200
    url: https://www.laserlightcomms.com/page-sitemap.xml
  - status: 404
    url: https://api.github.com/orgs/laserlightcomms
  reason: no-developer-program
  state: none
created: '2026-08-23'
description: Laser Light Communications Inc. is a Reston, Virginia optical networking company, founded in 2012 and led by CEO Robert Brumley, that is assembling a "Multi-Domain Global Data Platform" — a carrier-neutral convergence of greenfield terrestrial and subsea optical fiber, carrier-neutral data centers and edge facilities, cable landing stations, and a planned 12-satellite medium-Earth-orbit free-space optical constellation branded HALO (All-Optical Hybrid Global Network). Its commercial products are Data Transport as a Service and Network on Demand, sold to service providers, hyperscalers, content distribution networks, financial institutions, governments and Fortune 1000 enterprises as a subscription/on-demand capacity model, orchestrated by an AI-driven network operating system across a stated 300+ points of presence and run from a 24x7 network operations center. Affiliates include Laser Light Global, Ltd. (London) and The HALO Network Company PTY Ltd. (Melbourne). Laser Light
  sells capacity and network services under contract; as of August 2026 it publishes no public developer program, API documentation, or machine-readable API contract, and laserlightcomms.com is a four-page WordPress marketing and investor site.
image: https://www.laserlightcomms.com/wp-content/uploads/2025/04/cropped-LaserLight_Logo_Dark-Dark.png
layout: provider
modified: '2026-08-23'
name: Laser Light Communications
nav: Providers
network: true
overview: 'Laser Light Communications is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Networking, Optical Networking, and Satellite.


  Laser Light Communications'' developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Laser Light Communications Plans Pricing
  plan_count: 0
  slug: laser-light-communications-plans-pricing
random_paper: 34
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.99
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laser-light-communications/laser-light-communications-2026-09-02T150211.png
security:
- kind: domain-security
  name: Laser Light Communications Domain Security
  slug: laser-light-communications-domain-security
  summary_line: TLSv1.3 · DMARC
slug: laser-light-communications
tags:
- Company
- Telecommunications
- Networking
- Optical Networking
- Satellite
- Subsea Cable
- Data Center
- Connectivity
- Infrastructure
- Space
website: https://www.laserlightcomms.com/
---
