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
  href: https://artifacts.apis.io/dayforce/security/dayforce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dayforce-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dayforce/llms/dayforce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dayforce-llms.txt
- group: agent
  href: https://artifacts.apis.io/dayforce/well-known/dayforce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dayforce-well-known.yml
- group: other
  href: https://artifacts.apis.io/dayforce/hosts/dayforce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dayforce-hosts.yml
- group: other
  href: https://artifacts.apis.io/dayforce/vendors/dayforce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dayforce-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dayforce.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.dayforce.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dayforce.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.dayforce.com/who-we-are/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.dayforce.com/blog
- group: start
  href: https://artifacts.apis.io/dayforce/getting-started
  title: ''
  type: GettingStarted
  url: /getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.dayforce.com/
- group: auth
  href: https://artifacts.apis.io/dayforce/security/dayforce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dayforce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dayforce/security/dayforce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dayforce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dayforce.com
- group: commercial
  href: https://artifacts.apis.io/dayforce/terms/dayforce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dayforce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dayforce/privacy/dayforce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dayforce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dayforce/eligibility/dayforce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dayforce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dayforce/ai-preferences/dayforce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dayforce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dayforce/data-license/dayforce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dayforce-data-license.yml
coverage:
  checked: '2026-10-14'
  detail: Developer portal at https://developers.dayforce.com returns HTML with heavy JavaScript and no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developers.dayforce.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Dayforce provides a comprehensive, AI‑powered Human Capital Management (HCM) platform that unifies HR, payroll, talent, workforce management, and analytics. The cloud‑based solution helps enterprises automate HR processes, gain real‑time insights, ensure compliance, and improve employee experiences across global workforces.
image: https://www.dayforce.com/getmedia/49e85ed8-2e0e-46ef-92f9-248e2972ccf8/hero-home-1200x627.jpg
layout: provider
modified: '2026-10-13'
name: Dayforce
nav: Providers
network: true
overview: 'Dayforce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HCM, Payroll, Workforce Management, and Talent Management.


  Dayforce''s developer surface includes support, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 18.8
      score: 28.5
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.36
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dayforce/dayforce-2026-11-03T130330.png
security:
- kind: domain-security
  name: Dayforce Domain Security
  slug: dayforce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dayforce Vulnerability Disclosure
  slug: dayforce-vulnerability-disclosure
  summary_line: no policy recorded
slug: dayforce
tags:
- Company
- HCM
- Payroll
- Workforce Management
- Talent Management
- Analytics
website: https://www.dayforce.com
---
