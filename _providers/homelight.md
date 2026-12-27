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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Partner-gated REST API for submitting buyer and seller leads to HomeLight, submitting Simple Sale cash-offer seller leads, and checking for duplicate leads before submission. Authentication is via a p
  name: HomeLight Partner API
  slug: homelight-partner-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/homelight/security/homelight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/homelight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.homelight.com
- group: other
  title: ''
  type: Company
  url: https://www.homelight.com/about
- group: company
  title: ''
  type: Press
  url: https://www.homelight.com/press
- group: company
  title: ''
  type: Careers
  url: https://www.homelight.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.homelight.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.homelight.com/blog
- group: other
  title: ''
  type: Agents
  url: https://www.homelight.com/agents
- group: other
  title: ''
  type: SimpleSale
  url: https://www.homelight.com/simple-sale
- group: other
  title: ''
  type: BuyBeforeYouSell
  url: https://www.homelight.com/buy-before-you-sell
- group: other
  title: ''
  type: HomeLoans
  url: https://www.homelight.com/home-loans
- group: other
  title: ''
  type: HELOC
  url: https://www.homelight.com/heloc
- group: other
  title: ''
  type: ClosingServices
  url: https://www.homelight.com/closing-services
- group: other
  title: ''
  type: Lenders
  url: https://lender.homelight.com/partners
- group: company
  title: ''
  type: PartnerAPI
  url: https://www.homelight.com/api_docs/partners
- group: build
  title: ''
  type: GitHub
  url: https://github.com/homelight
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/homelight
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/HomeLight
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/HomeLight
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@HomeLight
- group: operate
  title: ''
  type: Support
  url: mailto:support@homelight.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/homelight/joel-y
created: '2026-05-25'
description: 'HomeLight is a San Francisco–based real-estate technology company that matches home buyers and sellers with top-performing local real-estate agents and operates a stack of consumer-facing products that span the entire residential transaction: agent matching, Simple Sale cash-offer marketplace, Buy Before You Sell (BBYS) bridge financing, HomeLight Home Loans (NMLS #1529229), the HomeLight HELOC Card, and HomeLight Closing Services for title and escrow. The company ranks agents using historical performance data on home sales (price, speed, volume, geography, property type) and routes consumer leads to a curated network of agents, lenders, and cash-buyer investors. HomeLight exposes a private Partner API to lenders, brokerages, CRMs, and marketing partners (NerdWallet is its largest partner) for submitting leads (`/api/partner_lead/v2`), Simple Sale seller leads (`/leads/partner_simple_sale_lead`), and duplicate-lead checks (`/api/partner_dupe_lead_check`); credentials are issued
  on a per-partner basis via support@homelight.com. Beyond the Partner API, HomeLight has direct integrations with most major real-estate agent CRMs (Follow Up Boss, BoomTown, Sierra Interactive, Firepoint, Real Geeks, Brivity, Chime, LionDesk, KW Command). HomeLight has no public, self-service developer portal — the Partner API is gated by a commercial relationship, and there is no public OpenAPI spec, SDK, or open-source client published by the company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/homelight.png
layout: provider
modified: '2026-05-25'
name: HomeLight
nav: Providers
network: true
overview: 'HomeLight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, PropTech, Agent Matching, Cash Offers, and iBuyer.


  HomeLight''s developer surface includes engineering blog, GitHub presence, YouTube channel, support, and 18 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.1
  coverage:
    artifact_dirs: 6
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 12.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/homelight/homelight-2026-06-20T182818.png
security:
- kind: domain-security
  name: HomeLight Domain Security
  slug: homelight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: homelight
tags:
- Real Estate
- PropTech
- Agent Matching
- Cash Offers
- iBuyer
- Bridge Loans
- Buy Before You Sell
- Home Loans
- HELOC
- Title and Escrow
- Closing Services
- Lead Generation
- Partner API
- Mortgage
- Residential Real Estate
website: https://www.homelight.com
---
