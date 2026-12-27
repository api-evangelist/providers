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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://doublezero.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.malbeclabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doublezerofoundation
- group: company
  title: ''
  type: Blog
  url: https://doublezero.xyz/journal
- group: operate
  title: ''
  type: Support
  url: https://doublezero.xyz/contact-us
- group: company
  title: ''
  type: Careers
  url: https://doublezero.xyz/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://doublezero.xyz/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://doublezero.xyz/terms
- group: other
  title: ''
  type: Whitepaper
  url: https://doublezero.xyz/whitepaper.pdf
- group: build
  href: https://artifacts.apis.io/doublezero/cli/doublezero-cli.yml
  title: ''
  type: CLI
  url: cli/doublezero-cli.yml
- group: build
  href: https://artifacts.apis.io/doublezero/packages/doublezero-packages.yml
  title: ''
  type: Packages
  url: packages/doublezero-packages.yml
- group: agent
  href: https://artifacts.apis.io/doublezero/llms/doublezero-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/doublezero-llms.txt
- group: agent
  href: https://artifacts.apis.io/doublezero/well-known/doublezero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/doublezero-well-known.yml
- group: auth
  href: https://artifacts.apis.io/doublezero/well-known/doublezero-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/doublezero-security.txt
- group: auth
  href: https://artifacts.apis.io/doublezero/security/doublezero-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/doublezero-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://doublezero.xyz/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/doublezero/security/doublezero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doublezero-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/doublezero/terms/doublezero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/doublezero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/doublezero/privacy/doublezero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/doublezero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/doublezero/eligibility/doublezero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/doublezero-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/doublezero/data-license/doublezero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/doublezero-data-license.yml
created: '2026-07-17'
description: DoubleZero is a decentralized physical infrastructure network (DePIN) that builds and operates a global, permissionless, dedicated-fiber backbone for distributed systems like blockchains — delivering low-latency, high-throughput connectivity where milliseconds matter. Its two-ring architecture pairs edge-node filtering with private high-bandwidth transport, connecting Solana validators, RPCs, and market-data consumers directly to one another. The network is coordinated by onchain smart contracts on Solana and powered by the 2Z SPL token, which meters bandwidth access, rewards fiber and device contributors for measured performance, and drives stake delegation. Operators connect through the first-party `doublezero` CLI and `doublezerod` daemon. Founded by Austin Federa with Malbec Labs; backed by Multicoin Capital and Dragonfly Capital.
image: https://doublezero.xyz/og-image.jpg
layout: provider
modified: '2026-07-18'
name: DoubleZero
nav: Providers
network: true
overview: 'DoubleZero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, DePIN, Blockchain, and Networking.


  DoubleZero''s developer surface includes documentation, engineering blog, support, CLI, and 17 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 18.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doublezero/doublezero-2026-07-25T212328.png
security:
- kind: domain-security
  name: DoubleZero Domain Security
  slug: doublezero-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DoubleZero Vulnerability Disclosure
  slug: doublezero-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: doublezero
tags:
- Company
- Web3
- DePIN
- Blockchain
- Networking
- Infrastructure
- Solana
- Low Latency
- Fiber Network
- CLI
website: https://doublezero.xyz
---
