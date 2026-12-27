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
  type: BlogRSS
  url: https://montopay.com/feed/
- group: company
  title: ''
  type: Website
  url: https://montopay.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://montopay.com/privacy-notice/
- group: auth
  title: ''
  type: Compliance
  url: https://montopay.com/compliance-and-security-page/
- group: auth
  href: https://artifacts.apis.io/monto/security/monto-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/monto-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/monto/security/monto-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monto-domain-security.yml
- group: other
  href: https://artifacts.apis.io/monto/privacy/monto-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/monto-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/monto/compliance/monto-compliance.yml
  title: ''
  type: Attestations
  url: compliance/monto-compliance.yml
created: '2026-07-17'
description: Monto is a B2B payments platform that automates supplier-side billing and collection across customer accounts-payable (AP) portals. It connects suppliers to 500+ AP platforms, using AI to deliver and format invoices per portal, verify data, match invoices to purchase orders, track invoice and payment status in real time, and retrieve remittance details end to end. Integrations include a NetSuite bundle (Send to Monto), generic ERP integration, and email or web upload. Monto reports $10B+ collected across 67 countries. The company is SOC 2 Type II audited. Monto is backed by Scale Venture Partners. This profile has no public developer API or documentation surface as of enrichment.
image: https://montopay.com/wp-content/uploads/2025/03/imagine_LOGO_R_BLK.png
layout: provider
modified: '2026-10-06'
name: Monto
nav: Providers
network: true
overview: Monto is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, B2B Payments, Accounts Payable, and Invoicing.
random_paper: 37
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 8.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.21
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/monto/monto-2026-08-07T184221.png
security:
- kind: domain-security
  name: Monto Domain Security
  slug: monto-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Monto Trust Center
  slug: monto-trust-center
  summary_line: SOC 2 Type II
slug: monto
tags:
- Company
- Fintech
- B2B Payments
- Accounts Payable
- Invoicing
- Collection
- Supplier Portals
- ERP Integration
website: https://montopay.com/
---
