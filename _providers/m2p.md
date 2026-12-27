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
api_count: 1
apis:
- description: API platform for M2P Fintech as described on the developer portal.
  name: M2P Fintech API
  slug: m2p-fintech-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/m2p/well-known/m2p-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2p-security.txt
- group: auth
  href: https://artifacts.apis.io/m2p/well-known/m2p-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2p-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/m2p/well-known/m2p-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/m2p-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/m2p/well-known/m2p-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/m2p-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/m2p/llms/m2p-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/m2p-llms.txt
- group: other
  href: https://artifacts.apis.io/m2p/hosts/m2p-hosts.yml
  title: ''
  type: Hosts
  url: hosts/m2p-hosts.yml
- group: other
  href: https://artifacts.apis.io/m2p/vendors/m2p-vendors.yml
  title: ''
  type: Vendors
  url: vendors/m2p-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.m2pfintech.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://m2pfintech.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://m2pfintech.com/news/
- group: company
  title: ''
  type: Blog
  url: https://m2pfintech.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.m2pfintech.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.m2pfintech.com/
- group: auth
  href: https://artifacts.apis.io/m2p/security/m2p-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/m2p-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/m2p/security/m2p-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/m2p-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://m2pfintech.com
coverage:
  checked: '2026-12-06'
  detail: Developer portal https://developers.m2pfintech.com/ provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://developers.m2pfintech.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: M2P Fintech offers an AI‑native core platform that provides banking, lending and payment infrastructure. It enables fintechs, banks and other businesses to launch and operate services such as core banking, debit and credit cards, neobanking, loan origination, loan management, BNPL, UPI, prepaid and cross‑border payments, merchant acquiring and KYC compliance. The platform is API‑first, modular and configurable for rapid go‑to‑market and scalable growth.
image: https://m2pfintech.com/Assets/m2p-og-logo.png
layout: provider
modified: '2026-12-06'
name: M2p
nav: Providers
network: true
overview: 'M2p is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Lending, Payments, Card Issuance, and KYC.


  M2p''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.43
      facet: regulatory
      mean: 19.5
      score: 16.6
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 25.6
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/m2p/m2p-2026-12-08T225650.png
security:
- kind: domain-security
  name: M2p Domain Security
  slug: m2p-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: M2p Vulnerability Disclosure
  slug: m2p-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: m2p
tags:
- Banking
- Lending
- Payments
- Card Issuance
- KYC
- Merchant Acquiring
- Cross-Border Payments
- Fintech Infrastructure
website: https://m2pfintech.com
---
