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
- group: design
  href: https://artifacts.apis.io/vaultpay/conformance/vaultpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vaultpay-conformance.yml
- group: other
  href: https://artifacts.apis.io/vaultpay/hosts/vaultpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vaultpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/vaultpay/integrations/vaultpay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vaultpay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vaultpay/vendors/vaultpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vaultpay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vaultpay/security/vaultpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vaultpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vaultpay.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vaultpay.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vaultpay.io/privacy
coverage:
  checked: '2026-12-24'
  detail: Vaultpay is a consumer Visa-card and mobile-money app for the DRC whose site (www.vaultpay.io) links only to its app, privacy policy and account-deletion form; it names no developer docs, API reference or spec, and api.vaultpay.io (an inferred host, not advertised) answers 403 to every path.
  evidence:
  - status: 200
    url: https://www.vaultpay.io/
  - status: 200
    url: https://www.vaultpay.io/privacy
  - status: 403
    url: https://api.vaultpay.io/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Vaultpay is a Kinshasa-based consumer fintech app for the Democratic Republic of the Congo that gives people a Visa card without a bank account: users order a virtual or physical Visa card from their phone, top it up by mobile money or through an agent, send money instantly to other Vaultpay users, and see and manage recurring card payments. Vaultpay is approved by the Banque Centrale du Congo as a related-services provider; funds are held at, and cards are issued by, partner bank Ecobank RDC. Backed by Y Combinator. Vaultpay publishes no public developer API or documentation.'
image: https://www.vaultpay.io/assets/vaultpay-icon.png
layout: provider
modified: '2026-12-24'
name: Vaultpay
nav: Providers
network: true
overview: Vaultpay is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Payments, Cards, and Mobile Money.
random_paper: 6
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 19.5
      score: 14.1
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vaultpay Domain Security
  slug: vaultpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vaultpay
tags:
- Company
- Fintech
- Payments
- Cards
- Mobile Money
- Consumer
- Africa
website: https://www.vaultpay.io/
---
