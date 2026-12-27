---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - sandbox
  - '{''url'': ''https://www.apr.io/'', ''status'': 307, ''note'': ''declared website redirects to https://www.capricorn.tech/ — a different registrable domain (apr.io -> capricorn.tech), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://www.apr.io/
- group: docs
  title: aPriori Docs (GitBook)
  type: Documentation
  url: https://aprlabs.gitbook.io/apriori-docs
- group: start
  title: Introduction to aPriori
  type: GettingStarted
  url: https://apriori-docs.gitbook.io/apriori-docs/introduction-to-apriori
- group: operate
  title: Roadmap
  type: Roadmap
  url: https://apriori-docs.gitbook.io/apriori-docs/growth/roadmap
- group: company
  title: aPriori Substack
  type: Blog
  url: https://0xapr.substack.com/
- group: start
  title: aPriori Staking App
  type: SignUp
  url: https://stake.apr.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.notion.so/apriorimev/aPriori-Network-Inc-Terms-of-Use-7079e2f8b4a24e6daf52141090fb15ea
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.notion.so/apriorimev/aPriori-Network-Inc-Privacy-Policy-9792521a7be44bcb8fb8e850980c4343
- group: other
  title: MiCA White Paper aPriori (APR) v1.0
  type: Whitepaper
  url: https://www.apr.io/whitepaper.pdf
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/apr
- group: start
  href: https://artifacts.apis.io/april/sandbox/april-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/april-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/april/llms/april-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/april-llms.txt
- group: auth
  href: https://artifacts.apis.io/april/security/april-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/april-domain-security.yml
created: '2026-07-17'
description: April (aPriori, apr.io) is a MEV-powered liquid staking protocol on the Monad blockchain. Users stake MON tokens through aPriori's self-custodial staking vault and receive aprMON, a reward-bearing liquid staking token that accrues proof-of-stake plus MEV yield and can be used across Monad DeFi while retaining full custody. The protocol also operates Swapr (a DEX aggregator), an order-flow segmentation and MEV infrastructure layer, and the $APR token with an APR Boost rewards program. aPriori is documented on GitBook with an introduction, a Monad testnet guide, a MON faucet guide, and a smart-contract integration reference; it is a smart-contract protocol rather than a keyed REST API. Surfaced into the API Evangelist network as a crypto portfolio lead.
image: https://www.apr.io/opengraph-image.jpg
layout: provider
modified: '2026-07-18'
name: April
nav: Providers
network: true
overview: 'April is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, DeFi, and Liquid Staking.


  April''s developer surface includes documentation, getting-started guide, engineering blog, signup flow, sandbox, and 8 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/april/april-2026-07-25T200905.png
security:
- kind: domain-security
  name: April Domain Security
  slug: april-domain-security
  summary_line: TLSv1.3 · HSTS
slug: april
tags:
- Company
- Cryptocurrency
- Blockchain
- DeFi
- Liquid Staking
- Monad
- MEV
- Staking
- Web3
website: https://www.apr.io/
---
