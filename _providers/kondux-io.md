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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kondux provides AI‑driven autonomous financial agent security platform.
  name: Kondux API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kondux-io/llms/kondux-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kondux-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kondux-io/well-known/kondux-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kondux-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kondux-io/hosts/kondux-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kondux-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kondux-io/vendors/kondux-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kondux-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kondux.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kondux.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kondux
- group: auth
  href: https://artifacts.apis.io/kondux-io/security/kondux-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kondux-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kondux.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kondux.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kondux.io/ai-trading-agent-security
- group: company
  title: ''
  type: Blog
  url: https://kondux-web3-technologies.medium.com/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Kondux_KNDX
coverage:
  checked: '2026-11-14'
  detail: Docs are served via a JavaScript‑rendered GitBook site, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://docs.kondux.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: Kondux provides AI-driven autonomous financial agent security, offering pre‑execution policy checks, risk screening, mandate validation, and decision receipts for agentic commerce. Its platform protects autonomous money movement across wallets, tools, and exchanges, ensuring identity, authority, and compliance before transactions are executed. The suite includes the Seraph firewall, Omniforge asset tokenization, and integration with NVIDIA GDN, delivering a trust layer for AI trading agents and programmable NFTs.
image: https://kondux.io/og.png
layout: provider
modified: '2026-11-13'
name: Kondux
nav: Providers
network: true
overview: 'Kondux is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Finance, Security, Agentic Commerce, and Blockchain.


  Kondux''s developer surface includes documentation, getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kondux-io/kondux-io-2026-12-08T223307.png
security:
- kind: domain-security
  name: Kondux Domain Security
  slug: kondux-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kondux-io
tags:
- Artificial Intelligence
- Finance
- Security
- Agentic Commerce
- Blockchain
- NFT
website: https://www.kondux.io/
---
