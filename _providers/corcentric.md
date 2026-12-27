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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/corcentric/well-known/corcentric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corcentric-well-known.yml
- group: other
  href: https://artifacts.apis.io/corcentric/hosts/corcentric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corcentric-hosts.yml
- group: other
  href: https://artifacts.apis.io/corcentric/vendors/corcentric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corcentric-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corcentric.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://www.corcentric.com/contact-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corcentric.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://www.corcentric.com/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.corcentric.com/company/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.corcentric.com/blog/
- group: auth
  href: https://artifacts.apis.io/corcentric/security/corcentric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corcentric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corcentric.com
- group: commercial
  href: https://artifacts.apis.io/corcentric/terms/corcentric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corcentric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corcentric/privacy/corcentric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corcentric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corcentric/eligibility/corcentric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corcentric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/corcentric/ai-preferences/corcentric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/corcentric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/corcentric/data-license/corcentric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corcentric-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.corcentric.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-10-10'
description: Corcentric provides cloud‑based financial solutions that help organizations reduce fleet costs, accelerate cash flow, and improve overall financial performance. Their offerings include fleet management, financing, and managed accounts receivable services, delivering industry‑leading efficiency and cost savings for B2B enterprises.
image: https://www.corcentric.com/wp-content/uploads/2026/08/corcentric-logo-color-tagline-01.jpg
layout: provider
modified: '2026-10-10'
name: Corcentric
nav: Providers
network: true
overview: 'Corcentric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, B2B, Cloud, Fleet Management, and Receivables.


  Corcentric''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corcentric/corcentric-2026-11-03T125312.png
security:
- kind: domain-security
  name: Corcentric Domain Security
  slug: corcentric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: corcentric
tags:
- Finance
- B2B
- Cloud
- Fleet Management
- Receivables
website: https://www.corcentric.com
---
