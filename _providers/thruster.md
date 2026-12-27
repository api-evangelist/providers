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
  url: https://www.thruster.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://thruster.gitbook.io/thruster
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThrusterX
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thruster.gitbook.io/thruster/informational/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thruster.gitbook.io/thruster/informational/privacy-policy
- group: agent
  href: https://artifacts.apis.io/thruster/llms/thruster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thruster-llms.txt
- group: auth
  href: https://artifacts.apis.io/thruster/security/thruster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thruster-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thruster/security/thruster-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thruster-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://thruster.gitbook.io/thruster/informational/audit-and-security
- group: commercial
  href: https://artifacts.apis.io/thruster/terms/thruster-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thruster-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thruster/privacy/thruster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thruster-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thruster/eligibility/thruster-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thruster-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/thruster/ai-preferences/thruster-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/thruster-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/thruster/data-license/thruster-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thruster-data-license.yml
created: '2026-07-17'
description: Thruster was a yield-first decentralized exchange (DEX) built natively on the Blast Ethereum Layer 2, offering Uniswap-style v2 and v3 concentrated liquidity AMMs, a stableswap AMM, and a token launchpad. Backed by Pantera Capital, the protocol shut down on July 29, 2025 after completing THRUST holder redemptions; its thruster.finance website is offline, while the GitBook documentation and the ThrusterX GitHub organization (Solidity contracts and audit reports) remain the surviving public record. No REST/HTTP API was published; the developer surface was on-chain smart contracts on Blast.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thruster.png
layout: provider
modified: '2026-07-21'
name: Thruster
nav: Providers
network: true
overview: 'Thruster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, DeFi, Decentralized Exchange, and BLAST.


  Thruster''s developer surface includes documentation and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 20.6
      score: 24.1
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Thruster Domain Security
  slug: thruster-domain-security
  summary_line: no transport/DNS hardening detected
- kind: vulnerability-disclosure
  name: Thruster Vulnerability Disclosure
  slug: thruster-vulnerability-disclosure
  summary_line: contact published
slug: thruster
tags:
- Company
- Cryptocurrency
- DeFi
- Decentralized Exchange
- BLAST
- AMM
- Ethereum
website: https://www.thruster.finance/
---
