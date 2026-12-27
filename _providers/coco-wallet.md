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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/coco-wallet/llms/coco-wallet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coco-wallet-llms.txt
- group: other
  href: https://artifacts.apis.io/coco-wallet/hosts/coco-wallet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coco-wallet-hosts.yml
- group: other
  href: https://artifacts.apis.io/coco-wallet/vendors/coco-wallet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coco-wallet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cocowallet.app/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cocowallet.app/politica-de-privacidad
- group: auth
  href: https://artifacts.apis.io/coco-wallet/security/coco-wallet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coco-wallet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cocowallet.app
coverage:
  checked: '2026-12-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's hosts.
  evidence:
  - status: 403
    url: https://api.cocowallet.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Coco Wallet is a digital wallet platform that enables users to receive, send, and save money in US dollars without a traditional bank. It supports stablecoins such as USDC and USDT, offers virtual accounts for the US and Europe, and provides mobile payments. The service is available via a mobile app and aims to simplify cross‑border transfers and digital dollar transactions for individuals and businesses.
image: https://cocowallet.app/og-image.png
layout: provider
modified: '2026-12-14'
name: Coco Wallet
nav: Providers
network: true
overview: Coco Wallet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Digital Wallet, Stablecoins, Mobile Payments, and Cross-border Transfers.
random_paper: 34
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 19.5
      score: 9.3
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.41
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Coco Wallet Domain Security
  slug: coco-wallet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coco-wallet
tags:
- Fintech
- Digital Wallet
- Stablecoins
- Mobile Payments
- Cross-border Transfers
website: https://cocowallet.app
---
