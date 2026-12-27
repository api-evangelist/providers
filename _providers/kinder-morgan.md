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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kindermorgan.com/ETV/KM-RNG/Resources/Insights/Terms-to-Know-for-Achieving-Emissions-Reduction-with-Renewable-Natural-Gas
- group: company
  title: ''
  type: Newsroom
  url: https://ir.kindermorgan.com/news/
- group: other
  href: https://artifacts.apis.io/kinder-morgan/hosts/kinder-morgan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kinder-morgan-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.kindermorgan.com/About-Us/Management
- group: company
  title: ''
  type: Blog
  url: https://ir.kindermorgan.com/news/
- group: auth
  href: https://artifacts.apis.io/kinder-morgan/security/kinder-morgan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinder-morgan-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kinder-morgan
- group: company
  title: ''
  type: Website
  url: https://www.kindermorgan.com
- group: other
  title: ''
  type: PipelineEBB
  url: https://pipeline.kindermorgan.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.kindermorgan.com
- group: company
  title: ''
  type: Careers
  url: https://www.kindermorgan.com/Careers
- group: other
  title: ''
  type: Operations
  url: https://www.kindermorgan.com/operations
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kindermorgan.com/Privacy-Policy
- group: operate
  title: ''
  type: Contact
  url: https://www.kindermorgan.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kindermorgan.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/kinder-morgan/privacy/kinder-morgan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kinder-morgan-privacy-policy.yml
coverage:
  checked: '2026-10-20'
  detail: Kinder Morgan publishes pipeline postings only as a human-facing Electronic Bulletin Board at pipeline.kindermorgan.com, and api.kindermorgan.com does not resolve; no developer docs, contract or MCP surface exists on its hosts.
  evidence:
  - status: 200
    url: https://pipeline.kindermorgan.com
  - status: 0
    url: https://api.kindermorgan.com/openapi.json
  - status: 404
    url: https://www.kindermorgan.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-03-21'
description: Kinder Morgan is one of the largest energy infrastructure companies in North America, owning and operating pipelines and terminals that transport natural gas, refined petroleum products, crude oil, carbon dioxide, and other commodities. Kinder Morgan publishes pipeline informational postings and capacity data through Electronic Bulletin Board (EBB) portals; no public REST API or developer program has been identified at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kinder-morgan.png
layout: provider
modified: '2026-10-06'
name: Kinder Morgan
nav: Providers
network: true
overview: 'Kinder Morgan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Crude Oil, Energy, Fortune 500, Midstream, and Natural Gas.


  Kinder Morgan''s developer surface includes engineering blog and 15 more developer resources.'
press:
- date: ''
  title: 'Kinder Morgan''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/kinder-morgan-ai-strategy-analysis-of-dominance-in-energy-infrastructure-ai/
- date: ''
  title: Kinder Morgan Reports Second Quarter 2024 Financial ...
  url: https://ir.kindermorgan.com/news/news-details/2024/Kinder-Morgan-Reports-Second-Quarter-2024-Financial-Results/default.aspx
- date: ''
  title: Kinder Morgan Earnings Miss; AI, Cryptocurrency Demand ...
  url: https://www.investors.com/news/kinder-morgan-earnings-ai-cryptocurrency-demand/
- date: ''
  title: Kinder Morgan Sees Artificial Intelligence (AI) Driving ...
  url: https://www.barchart.com/story/news/25792032/kinder-morgan-sees-artificial-intelligence-ai-driving-growth-but-not-how-you-think
- date: ''
  title: User | chroniclejournal.com - The Backbone of the AI Revolution
  url: http://markets.chroniclejournal.com/chroniclejournal/article/finterra-2026-4-15-the-backbone-of-the-ai-revolution-a-comprehensive-research-feature-on-kinder-morgan-inc-kmi
random_paper: 6
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.29
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 9.3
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
screenshot: https://apis.io/screenshots/kinder-morgan/kinder-morgan-2026-06-20T184040.png
security:
- kind: domain-security
  name: Kinder Morgan Domain Security
  slug: kinder-morgan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kinder-morgan
tags:
- Crude Oil
- Energy
- Fortune 500
- Midstream
- Natural Gas
- Pipelines
- Terminal
- Oil and Gas
website: https://www.kindermorgan.com
---
