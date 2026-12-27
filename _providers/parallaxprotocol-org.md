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
    cli: quarter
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Parallax Protocol developer API documented at the Parallax Docs site.
  name: Parallax API
  slug: parallax-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/parallaxprotocol-org/cli/parallaxprotocol-org-cli.yml
  title: ''
  type: CLI
  url: cli/parallaxprotocol-org-cli.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ParallaxProtocol/parallax/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/parallaxprotocol-org/llms/parallaxprotocol-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parallaxprotocol-org-llms.txt
- group: other
  href: https://artifacts.apis.io/parallaxprotocol-org/a2a/parallaxprotocol-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/parallaxprotocol-org-a2a.yml
- group: auth
  href: https://artifacts.apis.io/parallaxprotocol-org/well-known/parallaxprotocol-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/parallaxprotocol-org-security.txt
- group: agent
  href: https://artifacts.apis.io/parallaxprotocol-org/well-known/parallaxprotocol-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parallaxprotocol-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/parallaxprotocol-org/hosts/parallaxprotocol-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/parallaxprotocol-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/parallaxprotocol-org/vendors/parallaxprotocol-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/parallaxprotocol-org-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parallaxprotocol.org/en/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParallaxProtocol
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ParallaxProtocol/parallax/releases/latest
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.parallaxprotocol.org\
- group: auth
  href: https://artifacts.apis.io/parallaxprotocol-org/security/parallaxprotocol-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/parallaxprotocol-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/parallaxprotocol-org/security/parallaxprotocol-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parallaxprotocol-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parallaxprotocol.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.parallaxprotocol.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.parallaxprotocol.org
- group: start
  title: ''
  type: GettingStarted
  url: https://parallaxprotocol.org/en/get-started
- group: operate
  title: ''
  type: StatusPage
  url: https://status.parallaxprotocol.org
- group: other
  title: ''
  type: Explorer
  url: https://explorer.parallaxprotocol.org
- group: company
  title: ''
  type: Blog
  url: https://parallaxprotocol.org/en/blog
created: '2026-11-20'
description: Parallax Protocol is a peer‑to‑peer electronic cash system that implements a programmable gold cryptocurrency secured by proof‑of‑work and real‑world energy consumption. It offers a fixed supply, sound money design, and a suite of tools including wallets, nodes, and developer guides. The project aims to provide a decentralized, censorship‑resistant payment network with transparent economics and open source implementations.
image: https://parallaxprotocol.org/og.png?v=4
layout: provider
modified: '2026-11-20'
name: Parallax Protocol
nav: Providers
network: true
overview: 'Parallax Protocol is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Blockchain, Cryptocurrency, Open Source, and Decentralized.


  Parallax Protocol''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, engineering blog, and 15 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parallax Protocol Domain Security
  slug: parallaxprotocol-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Parallax Protocol Vulnerability Disclosure
  slug: parallaxprotocol-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: parallaxprotocol-org
tags:
- Company
- Blockchain
- Cryptocurrency
- Open Source
- Decentralized
- Finance
website: https://parallaxprotocol.org/
---
