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
  href: https://artifacts.apis.io/sec3/security/sec3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sec3-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sec3.dev
- group: company
  title: ''
  type: Blog
  url: https://sec3.dev/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sec3-service
- group: operate
  title: ''
  type: Support
  url: https://sec3.dev/contact
- group: agent
  href: https://artifacts.apis.io/sec3/llms/sec3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sec3-llms.txt
- group: agent
  href: https://artifacts.apis.io/sec3/well-known/sec3-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sec3-well-known.yml
created: '2026-07-17'
description: Sec3 (formerly Soteria) is a Solana-native security firm, founded in 2021, providing smart-contract security audits, formal verification, and post-deployment on-chain monitoring for high-stakes protocols and institutions building on Solana. The team combines manual security review by experienced researchers with automated tooling and formal methods, and maintains open-source tools including the X-Ray static analysis scanner and IDL Guesser. Sec3 has secured protocols such as the Solana Foundation, Wormhole, Kamino Finance, Helium Network, Jupiter, Orca, Metaplex, and Solana Mobile, publishes an annual Solana Security Ecosystem Report, and offers free nonce and multisig monitoring tooling. Surfaced as a portfolio company of Multicoin Capital and enriched from Sec3's public surface; it is a security-services firm with no self-serve public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sec3.png
layout: provider
modified: '2026-07-21'
name: Sec3
nav: Providers
network: true
overview: 'Sec3 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web3, Security, Blockchain, and Solana.


  Sec3''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 5.8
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
screenshot: https://apis.io/screenshots/sec3/sec3-2026-09-02T154647.png
security:
- kind: domain-security
  name: Sec3 Domain Security
  slug: sec3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sec3
tags:
- Company
- Web3
- Security
- Blockchain
- Solana
- Smart Contracts
- Auditing
- Formal Verification
website: https://sec3.dev
---
