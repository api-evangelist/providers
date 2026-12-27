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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fire-wallet/llms/fire-wallet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fire-wallet-llms.txt
- group: other
  href: https://artifacts.apis.io/fire-wallet/hosts/fire-wallet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fire-wallet-hosts.yml
- group: other
  href: https://artifacts.apis.io/fire-wallet/vendors/fire-wallet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fire-wallet-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fire-wallet/security/fire-wallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fire-wallet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fire.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fire.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fire.co/privacy/
- group: company
  title: ''
  type: Blog
  url: https://fire.co/news/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://fire.co
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Fire Wallet provides an end-to-end encrypted digital wallet for individuals, merchants, agents, and robots. Users can hold dollars privately, pay via handles, and move money to and from banks. The platform offers a wallet app across iPhone, Chrome, and Mac, with a single recovery phrase. It also supports merchant payment processing, AI agent payments via the e402 standard, and fleet deployment for robotic factories through Fire Blackbox. No subscription fees and free to download.
image: https://fire.co/images/share/wall.jpg
layout: provider
modified: '2026-12-16'
name: Fire Wallet
nav: Providers
network: true
overview: 'Fire Wallet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Wallets, Encryption, and Cryptocurrency.


  Fire Wallet''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.87
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fire Wallet Domain Security
  slug: fire-wallet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fire-wallet
tags:
- Company
- Payments
- Wallets
- Encryption
- Cryptocurrency
website: https://fire.co
---
