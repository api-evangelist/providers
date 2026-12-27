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
  href: https://artifacts.apis.io/alleghany/security/alleghany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alleghany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.alleghany.com
- group: operate
  title: ''
  type: ContactUs
  url: https://www.alleghany.com/contact-us/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.berkshirehathaway.com
- group: other
  title: TransRe (Transatlantic Reinsurance Company)
  type: Subsidiary
  url: https://www.transre.com
- group: other
  title: RSUI Group
  type: Subsidiary
  url: https://www.rsui.com
- group: other
  title: CapSpecialty
  type: Subsidiary
  url: https://www.capspecialty.com
- group: other
  title: Jazwares
  type: Subsidiary
  url: https://www.jazwares.com
- group: start
  title: RSUI Broker Portal
  type: AgentLogin
  url: https://www.rsui.com/brokers/
- group: operate
  title: Berkshire Hathaway Acquires Alleghany (Mar 21, 2022)
  type: PressRelease
  url: https://www.berkshirehathaway.com/news/MAR2122.pdf
- group: build
  title: TransRe (empty - 0 public repos)
  type: GitHubOrganization
  url: https://github.com/TransRe
created: '2026-04-19'
description: Alleghany Corporation is a holding company engaged in property and casualty reinsurance and insurance through its subsidiaries, with additional investments in non-financial businesses held via Alleghany Capital. Founded in 1929 by railroad entrepreneurs Oris and Mantis Van Sweringen, the company transitioned over decades from rail holdings into specialty insurance and reinsurance, and is headquartered at One Rockefeller Plaza in New York City. Its principal insurance subsidiaries are Transatlantic Reinsurance Company (TransRe), a global reinsurer founded in 1977 with roughly 600 employees across 23 offices and more than $40 billion in claims paid to date; RSUI Group, a wholesale excess and surplus (E&S) underwriter spanning Property, Casualty, Professional Liability, Management Liability, and Binding Authority lines; and CapSpecialty, a specialty casualty and surety underwriter. Alleghany Capital holds non-insurance operating companies including toy and collectibles maker Jazwares
  (Squishmallows, Pokémon, Roblox, Fortnite licensed lines). On March 21, 2022, Berkshire Hathaway announced an $11.6 billion all-cash acquisition of Alleghany at $848.02 per share, which closed in October 2022. Alleghany now operates as a wholly-owned subsidiary of Berkshire Hathaway, contributing approximately $8.8 billion in 2025 gross premiums written and roughly $14 billion in insurance float to the parent. As a holding company whose operating units distribute exclusively through reinsurance intermediaries, wholesale brokers, and independent agents, Alleghany and its subsidiaries do not publish a developer portal, OpenAPI specifications, SDKs, or any other machine-readable API artifacts; the only digital surfaces exposed publicly are gated broker and agent login portals.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alleghany.png
layout: provider
modified: '2026-05-23'
name: Alleghany
nav: Providers
network: true
overview: Alleghany is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Reinsurance, Property and Casualty, Specialty Insurance, and Excess and Surplus.
press:
- date: ''
  title: Familiarity, similarity driving Berkshire's Alleghany deal
  url: https://www.spglobal.com/market-intelligence/en/news-insights/articles/2022/3/familiarity-similarity-driving-berkshire-s-alleghany-deal-69456428
- date: ''
  title: Berkshire Hathaway to acquire Alleghany for $11.6bn
  url: https://www.reinsurancene.ws/berkshire-hathaway-to-acquire-alleghany-for-11-6bn/
- date: ''
  title: Warren Buffett ends drought with Berkshire's $11.6 bln ...
  url: https://www.reuters.com/business/finance/berkshire-hathaway-acquire-alleghany-116-bln-deal-2022-03-21/
- date: ''
  title: Berkshire Hathaway Insurance Vice Chair Calls AI 'Very ...
  url: https://news.ambest.com/NewsContent.aspx?refnum=274297&altsrc=23
- date: ''
  title: Alleghany Capital Corporation Announces Investment In ...
  url: https://www.prnewswire.com/news-releases/alleghany-capital-corporation-announces-investment-in-ips-integrated-project-services-300170111.html
random_paper: 29
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.4
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alleghany/alleghany-2026-07-25T195644.png
security:
- kind: domain-security
  name: Alleghany Domain Security
  slug: alleghany-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: alleghany
tags:
- Insurance
- Reinsurance
- Property and Casualty
- Specialty Insurance
- Excess and Surplus
- Surety
- Financial Services
- Holding Company
- Berkshire Hathaway Subsidiary
- Toys And Collectibles
- Fortune 500
website: https://www.alleghany.com
---
