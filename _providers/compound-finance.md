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
- group: auth
  href: https://artifacts.apis.io/compound-finance/well-known/compound-finance-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/compound-finance-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/compound-finance/well-known/compound-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/compound-finance-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/compound-finance/hosts/compound-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/compound-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/compound-finance/vendors/compound-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/compound-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compound.xyz/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compound.xyz/privacy-policy
- group: auth
  href: https://artifacts.apis.io/compound-finance/security/compound-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/compound-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/compound-finance/security/compound-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/compound-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compoundlabs.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.compound.xyz/
- group: docs
  title: ''
  type: APIReference
  url: https://api.compound.xyz/
- group: company
  title: ''
  type: Blog
  url: https://blog.compound.xyz/
- group: commercial
  href: https://artifacts.apis.io/compound-finance/terms/compound-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/compound-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/compound-finance/privacy/compound-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/compound-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/compound-finance/eligibility/compound-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/compound-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/compound-finance/ai-preferences/compound-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/compound-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/compound-finance/data-license/compound-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/compound-finance-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.compound.xyz
  - status: 200
    url: https://www.hiive.com/securities/compound-finance-stock
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-10'
description: Compound Finance is a decentralized finance (DeFi) protocol that enables users to earn interest on crypto assets by supplying them to liquidity pools and to borrow assets against collateral. It operates on multiple blockchains, offering transparent, algorithmic interest rates and governance through COMP token holders. The platform provides a suite of APIs for market data, account management, and protocol interactions, supporting developers building DeFi applications.
image: https://framerusercontent.com/images/bnPNZFQ54oKYRQG78PxAAYin8A.jpg
layout: provider
modified: '2026-10-10'
name: Compound Finance
nav: Providers
network: true
overview: 'Compound Finance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Finance, Lending, Cryptocurrency, and Blockchain.


  Compound Finance''s developer surface includes documentation, API reference, engineering blog, and 15 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.15
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 14.0
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/compound-finance/compound-finance-2026-11-03T125015.png
security:
- kind: domain-security
  name: Compound Finance Domain Security
  slug: compound-finance-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Compound Finance Vulnerability Disclosure
  slug: compound-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: compound-finance
tags:
- DeFi
- Finance
- Lending
- Cryptocurrency
- Blockchain
website: https://compoundlabs.xyz
---
