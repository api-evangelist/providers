---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Persefoni's Integration Hub connects the CMAP platform to enterprise systems so emissions-relevant activity data flows in automatically rather than via manual upload. It bundles pre-built connectors f
  name: Persefoni Integration Hub
  slug: integration-hub
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/persefoni/plans/persefoni-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/persefoni-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/persefoni/rate-limits/persefoni-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/persefoni-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/persefoni/finops/persefoni-finops.yml
  title: ''
  type: FinOps
  url: finops/persefoni-finops.yml
- group: auth
  href: https://artifacts.apis.io/persefoni/security/persefoni-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/persefoni-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/persefoni/security/persefoni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/persefoni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.persefoni.com/
- group: other
  title: ''
  type: Platform
  url: https://www.persefoni.com/platform
- group: other
  title: ''
  type: ForBusiness
  url: https://www.persefoni.com/for-business
- group: other
  title: ''
  type: ForFinancialServices
  url: https://www.persefoni.com/for-financial-services
- group: build
  title: ''
  type: IntegrationHub
  url: https://www.persefoni.com/product/integration-hub
- group: company
  title: ''
  type: Partners
  url: https://www.persefoni.com/partners
- group: other
  title: ''
  type: Resources
  url: https://www.persefoni.com/resources
- group: auth
  title: ''
  type: Security
  url: https://www.persefoni.com/documents/security
- group: operate
  title: ''
  type: Contact
  url: https://www.persefoni.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/persefoni-ai/
- group: company
  title: ''
  type: Blog
  url: https://www.persefoni.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/persefoni/compliance/persefoni-compliance.yml
  title: ''
  type: Attestations
  url: compliance/persefoni-compliance.yml
created: '2026-05-23'
description: Persefoni is a climate management and accounting platform (CMAP) used by enterprises and financial institutions to measure, report, and reduce greenhouse gas emissions. The platform serves more than 9,000 sustainability teams and covers Scope 1, 2, and 3 emissions, financed emissions for financial services (PCAF), and disclosures aligned to SBTi, TCFD, CSRD, SEC, and SASB. Persefoni also ships PersefoniAI and the Persefoni Copilot for in-product carbon accounting expertise. An Integration Hub provides pre-built connectors to enterprise systems (AWS, SAP Concur, Expensify, Navan, Google Sheets, Coupa, NetSuite, Stripe, utilities). Persefoni does not publish a fully open, self-service API portal; programmatic access is delivered through customer and partner channels.
finops:
- has_sources: false
  method: generated
  name: Persefoni Finops
  primary_unit: ''
  service_category: API
  slug: persefoni-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/persefoni.png
layout: provider
modified: '2026-05-23'
name: Persefoni
nav: Providers
network: true
overview: 'Persefoni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Climate, Carbon Accounting, CMAP, ESG, and Financed Emissions.


  Persefoni''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: Persefoni Plans Pricing
  plan_count: 1
  slug: persefoni-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Persefoni Rate Limits
  slug: persefoni-rate-limits
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 11.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.77
  coverage:
    artifact_dirs: 10
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/persefoni/persefoni-2026-06-20T191612.png
security:
- kind: domain-security
  name: Persefoni Domain Security
  slug: persefoni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Persefoni Trust Center
  slug: persefoni-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, GDPR, CSA STAR
slug: persefoni
tags:
- Climate
- Carbon Accounting
- CMAP
- ESG
- Financed Emissions
- PCAF
- Disclosure
- CSRD
- SBTi
- Sustainability
- Enterprise
website: https://www.persefoni.com/
---
