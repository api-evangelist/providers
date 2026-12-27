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
- group: start
  title: ''
  type: Login
  url: https://app.billtrust.com/login
- group: company
  title: ''
  type: Website
  url: https://www.billtrust.com/
- group: operate
  title: ''
  type: Support
  url: https://help.billtrust.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.billtrust.com/
- group: company
  title: ''
  type: Blog
  url: https://www.billtrust.com/resources/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/billtrust
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.billtrust.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.billtrust.com/legal
- group: auth
  title: ''
  type: Compliance
  url: https://www.billtrust.com/legal/data-privacy-certifications-to-security-and-compliance-certifications
- group: design
  href: https://artifacts.apis.io/billtrust/conformance/billtrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/billtrust-conformance.yml
- group: auth
  href: https://artifacts.apis.io/billtrust/security/billtrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/billtrust-domain-security.yml
- group: other
  href: https://artifacts.apis.io/billtrust/privacy/billtrust-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/billtrust-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/billtrust/compliance/billtrust-compliance.yml
  title: ''
  type: Attestations
  url: compliance/billtrust-compliance.yml
created: '2026-07-17'
description: Billtrust is an AI-powered accounts receivable and B2B payments technology company that helps businesses accelerate cash flow by automating the order-to-cash cycle. Its platform spans automated invoicing and invoice delivery, B2B payment acceptance across multiple modalities, AI-driven cash application that matches payments to invoices, intelligent collections, credit decisioning, and a B2B eCommerce storefront. Billtrust connects to more than 40 ERP systems and 260+ accounts-payable portals, serving manufacturing, distribution, equipment, medical, retail, transportation, and business-services companies. This API Evangelist profile was seeded from the Bain Capital Ventures portfolio; Billtrust does not currently publish an open public developer portal or OpenAPI, so enrichment captures its identity, compliance program, and domain security posture from public surfaces.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/billtrust.png
layout: provider
modified: '2026-07-18'
name: Billtrust
nav: Providers
network: true
overview: 'Billtrust is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounts Receivable, B2B Payments, and Invoicing.


  Billtrust''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 19.5
      score: 23.1
      weight: 0.15
    base: 18.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.81
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/billtrust/billtrust-2026-07-25T202953.png
security:
- kind: domain-security
  name: Billtrust Domain Security
  slug: billtrust-domain-security
  summary_line: TLSv1.3 · DMARC
slug: billtrust
tags:
- Company
- Fintech
- Accounts Receivable
- B2B Payments
- Invoicing
- Cash Application
- Collection
- Order-to-Cash
website: https://www.billtrust.com/
---
