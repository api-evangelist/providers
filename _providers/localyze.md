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
- group: auth
  href: https://artifacts.apis.io/localyze/security/localyze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/localyze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://localyze.com
- group: operate
  title: ''
  type: Support
  url: https://help.localyze.com
- group: company
  title: ''
  type: Blog
  url: https://localyze.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://localyze.com/subscription-options
- group: start
  title: ''
  type: SignUp
  url: https://localyze.com/demo
- group: start
  title: ''
  type: Login
  url: https://app.localyze.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://localyze.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://localyze.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Localyze
- group: operate
  title: ''
  type: StatusPage
  url: https://localyze.statuspage.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://localyze.com/release-log
- group: auth
  title: ''
  type: Compliance
  url: https://localyze.com/legal/security
- group: auth
  href: https://artifacts.apis.io/localyze/security/localyze-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/localyze-trust-center.yml
- group: design
  href: https://artifacts.apis.io/localyze/lifecycle/localyze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/localyze-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/localyze/privacy/localyze-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/localyze-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/localyze/compliance/localyze-compliance.yml
  title: ''
  type: Attestations
  url: compliance/localyze-compliance.yml
created: '2026-07-17'
description: Localyze is a global mobility and immigration platform that helps companies relocate and manage employees across borders. It centralizes visa and immigration case management, relocation and destination services, workations, and business-travel compliance in one system, with prebuilt two-way HRIS integrations (BambooHR, Personio, Workday, HiBob, SAP SuccessFactors, Okta, Google Workspace) that sync team data into Localyze cases and return immigration documents back to the HR system. Localyze is a Hamburg, Germany-based SaaS company backed by General Catalyst. As of this profile it publishes prebuilt HRIS connectors rather than a public developer API.
image: https://images.prismic.io/localyze-poc/Z8r_LxsAHJWomO3A_socialimage.png?auto=format,compress
layout: provider
modified: '2026-07-20'
name: Localyze
nav: Providers
network: true
overview: 'Localyze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Global Mobility, Immigration, Relocation, and Human Resources.


  Localyze''s developer surface includes support, engineering blog, pricing, signup flow, changelog, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 18.8
      score: 15.4
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/localyze/localyze-2026-07-25T225429.png
security:
- kind: domain-security
  name: Localyze Domain Security
  slug: localyze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Localyze Trust Center
  slug: localyze-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018, SOC 2, SOC 3, GDPR
slug: localyze
tags:
- Company
- Global Mobility
- Immigration
- Relocation
- Human Resources
- HRIS Integration
- Compliance
- Software-as-a-Service
website: https://localyze.com
---
