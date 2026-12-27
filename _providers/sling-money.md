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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://morsemoney.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/avianlabs
- group: company
  title: ''
  type: Blog
  url: https://morsemoney.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.morsemoney.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.morsemoney.com
- group: commercial
  title: ''
  type: Pricing
  url: https://morsemoney.com/fees
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morsemoney.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morsemoney.com/legal/privacypolicy-cookienotice
- group: auth
  title: ''
  type: Compliance
  url: https://morsemoney.com/legal/regulatory-compliance
- group: agent
  href: https://artifacts.apis.io/sling-money/well-known/sling-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sling-money-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sling-money/well-known/sling-money-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sling-money-security.txt
- group: agent
  href: https://artifacts.apis.io/sling-money/llms/sling-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sling-money-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://morsemoney.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/sling-money/security/sling-money-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sling-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sling-money/security/sling-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sling-money-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sling-money/security/sling-money-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sling-money-trust-center.yml
- group: design
  href: https://artifacts.apis.io/sling-money/conformance/sling-money-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sling-money-conformance.yml
- group: other
  href: https://artifacts.apis.io/sling-money/privacy/sling-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sling-money-privacy-policy.yml
created: '2026-07-17'
description: Sling Money — now operating as Morse, built by Avian Labs — is a consumer stablecoin-based global money-transfer app that lets people receive, hold, move, spend, send, and invest across 150+ countries and 40+ currencies from a single mobile app. Transfers settle on the Solana blockchain using regulated stablecoins (Paxos USDP, Circle EURC/USDC), and users can spend anywhere with a Visa card issued via Lead Bank. Avian Labs is MiCAR CASP-authorized by the AFM in the Netherlands (registration 41000005), a FinCEN-registered US Money Services Business (31000327638265), NMLS-registered (ID 2639252), and ISO/IEC 27001:2022 certified. Morse is a consumer fintech product and does not currently publish a public developer API, SDKs, or API documentation; this profile captures its identity, legal, security, and compliance surface.
image: https://morsemoney.com/og-default.png
layout: provider
modified: '2026-07-21'
name: Sling Money
nav: Providers
network: true
overview: 'Sling Money is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Stablecoins, Payments, and Money Transfer.


  Sling Money''s developer surface includes engineering blog, support, pricing, and 15 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    base: 21.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 22.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sling-money/sling-money-2026-09-02T155844.png
security:
- kind: domain-security
  name: Sling Money Domain Security
  slug: sling-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sling Money Vulnerability Disclosure
  slug: sling-money-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Sling Money Trust Center
  slug: sling-money-trust-center
  summary_line: ISO/IEC 27001:2022
slug: sling-money
tags:
- Company
- Cryptocurrency
- Stablecoins
- Payments
- Money Transfer
- Remittances
- Fintech
- Solana
- Consumer
website: https://morsemoney.com
---
