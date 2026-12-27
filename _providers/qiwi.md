---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://qiwi.com'', ''status'': 302, ''note'': ''declared website redirects to https://qplus.ru/ — a different registrable domain (qiwi.com -> qplus.ru), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Qiwi Agentic Access
  operation_count: 21
  slug: qiwi-agentic-access
  summary_line: 21 operations · 12 acting
api_count: 10
apis:
- description: API for legal entities to issue payouts to wallets, cards, and bank accounts with batch and individual transfer support.
  name: Qiwi Legal Entity Payouts
  slug: qiwi-legal-entity-payouts
- description: API for sending payouts directly to Qiwi wallets.
  name: Qiwi Wallet Payouts
  slug: qiwi-wallet-payouts
- description: API for issuing payouts to bank cards, wallets, and SBP (Faster Payments System) recipients.
  name: Qiwi Card Wallet SBP Payouts
  slug: qiwi-card-wallet-sbp-payouts
- description: API for topping up mobile phone balances across telecom operators.
  name: Qiwi Mobile Topups
  slug: qiwi-mobile-topups
- description: Banking-as-a-Service platform for issuing accounts, cards, and banking operations on top of Qiwi infrastructure.
  name: Qiwi Banking Platform
  slug: qiwi-baas
- description: API for client identification and KYC verification workflows.
  name: Qiwi Client Identification Service
  slug: qiwi-identification-service
- description: API to retrieve Qiwi terminal locations and their service capabilities.
  name: Qiwi Terminal Map
  slug: qiwi-terminal-map
- description: Personal Qiwi Wallet API for managing balance, transfers, payments, and transaction history for end users.
  name: Qiwi Wallet Personal
  slug: qiwi-wallet-personal
- description: Peer-to-peer payment API for accepting payments from individuals via payment forms and invoices.
  name: Qiwi P2P Payments
  slug: qiwi-p2p-payments
- baseURL: https://api.qiwi.com
  baseurl_source: spec
  description: The Partner API from Qiwi — 16 operation(s) for partner.
  name: Qiwi Partner API
  slug: qiwi-partner-api
artifact_total: 19
collections:
- collection_type: open
  name: QIWI Payments Partner API
  slug: open-qiwi-partner-api
- collection_type: open
  name: QIWI Payments API
  slug: open-qiwi
common:
- group: commercial
  href: https://artifacts.apis.io/qiwi/plans/qiwi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qiwi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qiwi/rate-limits/qiwi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qiwi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qiwi/finops/qiwi-finops.yml
  title: ''
  type: FinOps
  url: finops/qiwi-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://qplus.ru/blog/
- group: other
  href: https://artifacts.apis.io/qiwi/capabilities/qiwi-capability-edges.yml
  title: Qiwi Business Capability Map
  type: CapabilityMap
  url: capabilities/qiwi-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qiwi/agentic-access/qiwi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qiwi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qiwi/security/qiwi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qiwi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qiwi/authentication/qiwi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qiwi-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qiwi
- group: start
  title: ''
  type: Portal
  url: https://developer.qiwi.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/QIWI-API
- group: company
  title: ''
  type: Website
  url: https://qiwi.com
- group: operate
  title: ''
  type: Support
  url: https://qiwi.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qiwi.com/legal
created: '2026-03-16'
description: Qiwi provides payment reception, payouts, and banking platform APIs for processing wallet, card, mobile, and SBP transactions across Russia and CIS markets.
finops:
- has_sources: false
  method: generated
  name: Qiwi Finops
  primary_unit: request
  service_category: API
  slug: qiwi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qiwi.png
layout: provider
modified: '2026-10-06'
name: Qiwi
nav: Providers
network: true
overview: 'Qiwi is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Partner API, and 9 more. Tagged areas include Payments, Wallets, Payouts, Fintech, and Banking.


  The Qiwi catalog on APIs.io includes 1 Spectral governance ruleset.


  Qiwi''s developer surface includes engineering blog, authentication, developer portal, support, and 10 more developer resources.'
plans:
- name: Qiwi Plans Pricing
  plan_count: 3
  slug: qiwi-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 5
  name: Qiwi Rate Limits
  slug: qiwi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Qiwi API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: qiwi-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.69
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 37.2
    discoverability: 53.6
    operational_transparency: 11.9
  previous_composite: 27.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qiwi/qiwi-2026-06-20T192337.png
security:
- kind: authentication
  name: Qiwi Authentication
  slug: qiwi-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Qiwi Domain Security
  slug: qiwi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qiwi
tags:
- Payments
- Wallets
- Payouts
- Fintech
- Banking
website: https://qiwi.com
---
