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
  band: agent-aware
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Stellaroid Earn provides blockchain‑based credential verification and payment functions via a Soroban smart contract on the Stellar testnet. The API surface is documented in the contract reference pag
  name: Stellaroid Earn API
  slug: stellaroid-earn-api
- description: Stellaroid API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Stellaroid API
  slug: stellaroid-tech-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/stellaroid-tech/rules/stellaroid-tech-rules.yml
  title: ''
  type: Spectral
  url: rules/stellaroid-tech-rules.yml
- group: design
  href: https://artifacts.apis.io/stellaroid-tech/vocabulary/stellaroid-tech-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stellaroid-tech-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://stellaroid.tech/privacy
- group: design
  href: https://artifacts.apis.io/stellaroid-tech/conformance/stellaroid-tech-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stellaroid-tech-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stellaroid-tech/llms/stellaroid-tech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stellaroid-tech-llms.txt
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-v4-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stellaroid-tech-v4-security.txt
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-v3-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stellaroid-tech-v3-security.txt
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stellaroid-tech-security.txt
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-earn-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stellaroid-tech-earn-security.txt
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-beta-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stellaroid-tech-beta-security.txt
- group: agent
  href: https://artifacts.apis.io/stellaroid-tech/well-known/stellaroid-tech-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stellaroid-tech-well-known.yml
- group: other
  href: https://artifacts.apis.io/stellaroid-tech/hosts/stellaroid-tech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stellaroid-tech-hosts.yml
- group: other
  href: https://artifacts.apis.io/stellaroid-tech/vendors/stellaroid-tech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stellaroid-tech-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stellaroid.tech/status
- group: start
  title: ''
  type: SignUp
  url: https://stellaroid.tech/issuer/register
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/security/stellaroid-tech-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stellaroid-tech-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stellaroid-tech/security/stellaroid-tech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stellaroid-tech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stellaroid.tech/
- group: docs
  title: ''
  type: Documentation
  url: https://stellaroid.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://stellaroid.tech/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://stellaroid.tech/start
- group: operate
  title: ''
  type: Support
  url: https://stellaroid.tech/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stellaroid.tech/privacy
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI or other contract could be extracted.
  evidence:
  - status: 200
    url: https://stellaroid.tech/docs/contract
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Stellaroid provides a blockchain‑based credential verification and payment platform built on the Stellar testnet. It enables bootcamps, issuers, and employers to register certificate hashes, verify credentials, and execute instant payouts in XLM without traditional invoicing or platform fees. The service runs as a free pilot, with all on‑chain data publicly auditable, and aims to streamline hiring and credential validation for the Stellar ecosystem.
image: https://stellaroid.tech/opengraph-image?1582291e0e889984
layout: provider
modified: '2026-11-26'
name: Stellaroid
nav: Providers
network: true
overview: 'Stellaroid is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Credential Verification, Payments, Testnet, and Education.


  The Stellaroid catalog on APIs.io includes 1 Spectral governance ruleset.


  Stellaroid''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, and 18 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Stellaroid API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: stellaroid-tech-rules
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 19.5
      score: 18.8
      weight: 0.15
    base: 26.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stellaroid Domain Security
  slug: stellaroid-tech-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Stellaroid Vulnerability Disclosure
  slug: stellaroid-tech-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stellaroid-tech
tags:
- Blockchain
- Credential Verification
- Payments
- Testnet
- Education
website: https://stellaroid.tech/
---
