---
access_model:
  confidence: low
  label: Enterprise · Open access
  onboarding: open
  pricing: enterprise
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/edicom/hosts/edicom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/edicom-hosts.yml
- group: auth
  href: https://artifacts.apis.io/edicom/security/edicom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edicom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://edicomgroup.com
- group: company
  title: ''
  type: Blog
  url: https://edicomgroup.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://edicomgroup.com/resources/guides
- group: operate
  title: ''
  type: Support
  url: https://edicomgroup.com/contact
- group: start
  title: ''
  type: Login
  url: https://platform.edicomgroup.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.edicomgroup.com/privacy/index.htm
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.edicomgroup.com/legal/es/legal.htm
- group: company
  title: ''
  type: Newsroom
  url: https://edicomgroup.com/sitemap/news
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/edicom/
- group: company
  title: ''
  type: About
  url: https://edicomgroup.com/about-us
- group: commercial
  href: https://artifacts.apis.io/edicom/terms/edicom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/edicom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/edicom/privacy/edicom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/edicom-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/edicom/data-license/edicom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/edicom-data-license.yml
created: '2026-10-18'
description: EDICOM is a Spanish B2B data-integration company, operating since 1995 and headquartered in the Parque Tecnológico de Paterna, Valencia, that provides cloud EDI, electronic invoicing, VAT/tax reporting and international e-compliance solutions. Its EDICOM Global Platform and iPaaS integration platform connect businesses with trading partners and tax authorities via AS2, AS4, OFTP2, SFTP, VAN, web services and APIs, with real-time tax reporting coverage in 85+ countries.
image: https://edicomgroup.com/.resources/edicom-module/webresources/images/Logo-mini__blue.svg
layout: provider
modified: '2026-10-18'
name: Edicom
nav: Providers
network: true
overview: 'Edicom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EDI, E-Invoicing, Tax Compliance, and B2B Integration.


  Edicom''s developer surface includes engineering blog, documentation, support, and 12 more developer resources.'
plans:
- name: Edicom Plans Pricing
  plan_count: 0
  slug: edicom-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Edicom Rate Limits
  slug: edicom-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 25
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
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/edicom/edicom-2026-11-03T131317.png
security:
- kind: authentication
  name: Edicom Authentication
  slug: edicom-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Edicom Domain Security
  slug: edicom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: edicom
tags:
- Company
- EDI
- E-Invoicing
- Tax Compliance
- B2B Integration
- iPaaS
- VAT Reporting
- Peppol
website: https://edicomgroup.com
---
