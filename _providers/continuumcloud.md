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
- group: auth
  href: https://artifacts.apis.io/continuumcloud/security/continuumcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/continuumcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://continuumcloud.com
- group: company
  title: ''
  type: Blog
  url: https://continuumcloud.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://continuumcloud.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://continuumcloud.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://continuumcloud.com/terms/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/continuumcloud
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ContinuumCloud
- group: commercial
  href: https://artifacts.apis.io/continuumcloud/terms/continuumcloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/continuumcloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/continuumcloud/privacy/continuumcloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/continuumcloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/continuumcloud/eligibility/continuumcloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/continuumcloud-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/continuumcloud/data-license/continuumcloud-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/continuumcloud-data-license.yml
created: '2026-07-17'
description: 'ContinuumCloud is a Tampa, Florida-based provider of cloud software purpose-built for behavioral health and human services organizations. Its integrated suite spans three products: Welligent, an electronic health record (EHR) platform for caseload management, scheduling, clinical documentation and revenue-cycle management; DATIS e3, a unified human capital management (HCM) and payroll system covering recruiting, onboarding, timekeeping, talent management and workforce analytics; and CaredFor, a patient-engagement platform that builds online communities connecting clients, alumni and families. Formerly known as Behavioral Holdings and founded in 2020, the company draws on 25+ years of domain focus and is backed by Battery Ventures. ContinuumCloud does not publish a public developer API, OpenAPI definition, SDKs, or MCP server at this time; this profile captures its company identity and public web properties for the API Evangelist network.'
image: https://continuumcloud.com/wp-content/uploads/2022/03/cropped-CC_Thumbnail_v2.png
layout: provider
modified: '2026-07-18'
name: ContinuumCloud
nav: Providers
network: true
overview: 'ContinuumCloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Behavioral Health, Human Services, Electronic Health Records, and HCM.


  ContinuumCloud''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 18.8
      score: 8.5
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/continuumcloud/continuumcloud-2026-07-25T210335.png
security:
- kind: domain-security
  name: ContinuumCloud Domain Security
  slug: continuumcloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: continuumcloud
tags:
- Company
- Behavioral Health
- Human Services
- Electronic Health Records
- HCM
- Patient Engagement
- Payroll
- Healthcare
- Software-as-a-Service
- Mental Health
website: https://continuumcloud.com
---
