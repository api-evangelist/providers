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
- group: company
  title: ''
  type: Website
  url: https://sendwave.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sendwave.com/en/support
- group: company
  title: ''
  type: Blog
  url: https://www.sendwave.com/en/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendwave.com/en/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendwave.com/en/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/sendwave/security/sendwave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendwave-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sendwave/eligibility/sendwave-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendwave-eligibility.yml
created: '2026-07-17'
description: Sendwave is an international money-transfer service operated by Zepz (the fintech group behind WorldRemit) that lets people send money abroad directly from a mobile app, with a focus on low or no transfer fees and fast delivery to recipients across Africa, Asia and Latin America. Funds can be sent to mobile-money wallets, bank accounts and cash pickup in supported corridors. Sendwave is a consumer-facing app (iOS and Android) and is regulated as a money transmitter in the jurisdictions where it operates (NMLS No. 1179663). As of this profile it publishes no public developer API, SDKs, or developer portal; enrichment therefore captures its public identity, security posture, and support surface only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendwave.png
layout: provider
modified: '2026-07-21'
name: SendWave
nav: Providers
network: true
overview: 'SendWave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Money Transfer, Remittances, and Payments.


  SendWave''s developer surface includes support, engineering blog, and 5 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.45
      facet: regulatory
      mean: 19.5
      score: 9.8
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.59
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sendwave/sendwave-2026-09-02T154845.png
security:
- kind: domain-security
  name: SendWave Domain Security
  slug: sendwave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sendwave
tags:
- Company
- Fintech
- Money Transfer
- Remittances
- Payments
- Mobile
- Financial Services
website: https://sendwave.com/
---
