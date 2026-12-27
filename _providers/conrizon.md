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
- group: auth
  href: https://artifacts.apis.io/conrizon/security/conrizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conrizon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conrizon.com/en/
- group: company
  title: ''
  type: Blog
  url: https://conrizon.com/en/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conrizon.com/en/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conrizon.easy-software.com/de/contracts/agb/
- group: operate
  title: ''
  type: Support
  url: https://conrizon.com/en/contact/
- group: other
  href: https://artifacts.apis.io/conrizon/privacy/conrizon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conrizon-privacy-policy.yml
created: '2026-07-17'
description: conrizon AG is a German holding company, founded in 2020 and headquartered in Essen, that unites four of Europe's leading Enterprise Content Management (ECM) brands - easy software, PROXESS, HABEL, and Portal Systems (Shareflex), alongside the friendWorks professional-services unit - under one roof. The group provides legally compliant, audit-proof digital archiving (GDPR, GoBD, eIDAS), document management (DMS), invoice and procure-to-pay (P2P) processing, contract management, and HR/HCM software with automated workflows, plus AI services and connectors for SAP and Microsoft 365 / SharePoint. Solutions are offered cloud-native, in a private cloud, on-premises, or hybrid, and are relied on by more than 8,700 companies and organizations worldwide. conrizon is a portfolio company of Battery Ventures. It publishes a corporate marketing site but no public developer API or developer portal.
image: https://conrizon.com/wp-content/uploads/sites/2/AdobeStock_571638853-2.png
layout: provider
modified: '2026-07-18'
name: conrizon
nav: Providers
network: true
overview: 'conrizon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Content Management, ECM, Document Management, and Archiving.


  conrizon''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 18.8
      score: 7.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.69
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conrizon/conrizon-2026-07-25T210303.png
security:
- kind: domain-security
  name: conrizon Domain Security
  slug: conrizon-domain-security
  summary_line: TLSv1.3 · HSTS
slug: conrizon
tags:
- Company
- Enterprise Content Management
- ECM
- Document Management
- Archiving
- Invoice Processing
- Contract Management
- Human Resources
- SAP Integration
- Microsoft 365
- Germany
- B2B Software
website: https://conrizon.com/en/
---
