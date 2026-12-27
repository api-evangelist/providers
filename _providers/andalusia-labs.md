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
  url: https://andalusia-labs.com/
- group: company
  title: OpenGDP
  type: Website
  url: https://opengdp.network/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.opengdp.network/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.opengdp.network/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.opengdp.network/get-started/introduction/start-here.md
- group: start
  title: OpenGDP Demo
  type: Sandbox
  url: https://demo.opengdp.network/
- group: operate
  title: Discord
  type: Support
  url: https://discord.gg/opengdp
- group: operate
  title: Telegram
  type: Support
  url: https://t.me/OpenGDP_Network
- group: commercial
  title: ''
  type: TermsOfService
  url: https://andalusia-labs.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://andalusia-labs.com/privacy-policy
- group: auth
  title: OpenGDP Bug Bounty
  type: Security
  url: https://docs.opengdp.network/get-started/security/bug-bounty.md
- group: auth
  href: https://artifacts.apis.io/andalusia-labs/security/andalusia-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/andalusia-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/andalusia-labs/security/andalusia-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andalusia-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/andalusia-labs/llms/andalusia-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andalusia-labs-llms.txt
created: '2026-07-17'
description: Andalusia Labs is an applied research laboratory headquartered in Palo Alto building internet-native economic infrastructure. Its flagship platform, OpenGDP, is the "Global Base Layer for Programmable GDP" — an EVM-compatible execution layer and network stack for moving value (stablecoin settlement), programming assets (tokenized securities, deposits, and commodities), and orchestrating real-world economic workflows across enterprises, financial institutions, and governments with institutional-grade privacy, compliance, and audit controls. OpenGDP ships developer documentation (build applications, build networks, run validators), a live demo, and a smart-contract bug-bounty program. Backed by Pantera Capital, Founders Fund, Naval Ravikant, Anthony Pompliano, and the co-founders of Alchemy.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andalusia-labs.png
layout: provider
modified: '2026-07-17'
name: Andalusia Labs
nav: Providers
network: true
overview: 'Andalusia Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Stablecoins, and Tokenization.


  Andalusia Labs'' developer surface includes documentation, getting-started guide, sandbox, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.06
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 41.9
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andalusia-labs/andalusia-labs-2026-07-25T200216.png
security:
- kind: domain-security
  name: Andalusia Labs Domain Security
  slug: andalusia-labs-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Andalusia Labs Vulnerability Disclosure
  slug: andalusia-labs-vulnerability-disclosure
  summary_line: contact published
slug: andalusia-labs
tags:
- Company
- Cryptocurrency
- Blockchain
- Stablecoins
- Tokenization
- Payments
- DeFi
- Infrastructure
- EVM
website: https://andalusia-labs.com/
---
