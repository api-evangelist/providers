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
  url: https://portside.co
- group: company
  title: ''
  type: About
  url: https://portside.co/about
- group: build
  title: ''
  type: Integrations
  url: https://portside.co/integrations
- group: operate
  title: ''
  type: Support
  url: https://portside.co/support
- group: company
  title: ''
  type: Blog
  url: https://portside.co/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.portside.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portside.co/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portside.co/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://portside.co/security-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://portside.co/security-policy/
- group: design
  href: https://artifacts.apis.io/portside/conformance/portside-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portside-conformance.yml
- group: auth
  href: https://artifacts.apis.io/portside/security/portside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portside-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/portside/llms/portside-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/portside-llms.txt
- group: commercial
  href: https://artifacts.apis.io/portside/terms/portside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/portside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/portside/privacy/portside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/portside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/portside/eligibility/portside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/portside-eligibility.yml
created: '2026-07-17'
description: Portside is a cloud-based business aviation management software company headquartered in Cary, North Carolina, serving corporate flight departments, charter and managed fleets, fractional and aircraft management companies, business jet owners, and government and military aviation across more than 30 countries. The Portside Platform is a suite of modular applications spanning scheduling and flight operations, fleet and crew optimization, a crew staffing marketplace, managed-aircraft customer billing, aviation reporting and analytics, an aircraft owner portal, a Safety Management System (SMS), RiskAssist flight risk assessment, and hotel and car reservations. Portside integrates with a wide range of business aviation systems across scheduling, charter marketplaces, accounting, maintenance, expense management, CRM, payments, trip services, fuel management, and risk/safety, but does not publish a public developer API or self-service developer portal; integrations are arranged directly
  with the Portside team. Portside is backed by Insight Partners.
image: https://portside.co/static/img/favicon.4bca411dbdd4.ico
layout: provider
modified: '2026-07-20'
name: Portside
nav: Providers
network: true
overview: 'Portside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Aviation, Aviation Software, Flight Operations, and Scheduling.


  Portside''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 19.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 20.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/portside/portside-2026-09-02T151812.png
security:
- kind: domain-security
  name: Portside Domain Security
  slug: portside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portside
tags:
- Company
- Business Aviation
- Aviation Software
- Flight Operations
- Scheduling
- Fleet Management
- Crew Management
- Aircraft Management
- Safety Management
- Aviation Analytics
website: https://portside.co
---
