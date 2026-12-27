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
  url: https://www.taptapsend.com/
- group: operate
  title: ''
  type: Support
  url: https://support.taptapsend.com/hc/
- group: operate
  title: ''
  type: HelpCenter
  url: https://taptapsend.zendesk.com/hc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.taptapsend.com/privacy-policy/global-privacy-policy/gpp/en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.taptapsend.com/en/legal/terms-and-conditions
- group: auth
  href: https://artifacts.apis.io/taptapsend/security/taptapsend-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taptapsend-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.taptapsend.com/en/security
- group: auth
  href: https://artifacts.apis.io/taptapsend/security/taptapsend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taptapsend-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.taptapsend.com/en/about-us
- group: other
  href: https://artifacts.apis.io/taptapsend/privacy/taptapsend-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taptapsend-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taptapsend/compliance/taptapsend-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taptapsend-compliance.yml
created: '2026-07-17'
description: Taptap Send is a mobile money-transfer (remittance) application that lets people send money from Europe, the UK, the US, and Canada to family and businesses across Africa, Asia, and Latin America. The service supports bank deposits, mobile-money wallets, and cash pickups in 100+ receiving countries with competitive exchange rates and low fees, and operates as a licensed and regulated money transmitter (FCA regulated, SOC 2 and PCI DSS attested) with bank-level encryption. Taptap Send is a consumer-facing app and does not currently publish a public developer API, developer portal, or API documentation; this profile captures its company identity, security posture, and compliance program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taptapsend.png
layout: provider
modified: '2026-08-08'
name: Taptap Send
nav: Providers
network: true
overview: 'Taptap Send is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Money Transfer, Remittances, Fintech, and Payments.


  Taptap Send''s developer surface includes support and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.18
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/taptapsend/taptapsend-2026-09-02T162536.png
security:
- kind: domain-security
  name: Taptap Send Domain Security
  slug: taptapsend-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Taptap Send Trust Center
  slug: taptapsend-trust-center
  summary_line: SOC 2, PCI DSS
slug: taptapsend
tags:
- Company
- Money Transfer
- Remittances
- Fintech
- Payments
- Mobile Money
- Financial Services
website: https://www.taptapsend.com/
---
