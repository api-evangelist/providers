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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Payments API documented at TransferMate developer portal
  name: TransferMate Payments API
  slug: transfermate-payments-api
artifact_total: 4
asyncapis:
- description: ''
  name: Transfermate Webhooks
  slug: transfermate-webhooks
common:
- group: design
  href: https://artifacts.apis.io/transfermate/asyncapi/transfermate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transfermate-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.transfermate.com/company/security
- group: design
  href: https://artifacts.apis.io/transfermate/conformance/transfermate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transfermate-conformance.yml
- group: other
  href: https://artifacts.apis.io/transfermate/hosts/transfermate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transfermate-hosts.yml
- group: other
  href: https://artifacts.apis.io/transfermate/vendors/transfermate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transfermate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.transfermate.com/en/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.transfermate.com/company/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transfermate.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.transfermate.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.transfermate.com:443/onboarding-api
- group: docs
  title: ''
  type: Documentation
  url: https://developer.transfermate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.transfermateeducation.com/
- group: auth
  href: https://artifacts.apis.io/transfermate/security/transfermate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/transfermate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/transfermate/security/transfermate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transfermate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transfermate.com
coverage:
  checked: '2026-12-18'
  detail: Documentation pages are HTML with JavaScript rendering and no machine‑readable OpenAPI or other contract files were found.
  evidence:
  - status: 200
    url: https://docs.transfermate.com/payments-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: TransferMate provides a global payments infrastructure enabling embedded payment solutions for partners and their clients, supporting payments in over 140 currencies across 200+ countries, regulated with 100 licenses, and offering APIs for banks, fintechs and software providers.
layout: provider
modified: '2026-12-17'
name: TransferMate
nav: Providers
network: true
overview: 'TransferMate is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Embedded Payments, Global Payments, and Company.


  The TransferMate catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  TransferMate''s developer surface includes engineering blog, getting-started guide, documentation, and 12 more developer resources.'
random_paper: 12
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    base: 31.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TransferMate Domain Security
  slug: transfermate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: TransferMate Trust Center
  slug: transfermate-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: transfermate
tags:
- Fintech
- Payments
- Embedded Payments
- Global Payments
- Company
website: https://transfermate.com
---
