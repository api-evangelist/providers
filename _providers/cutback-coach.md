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
- group: agent
  href: https://artifacts.apis.io/cutback-coach/llms/cutback-coach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cutback-coach-llms.txt
- group: other
  href: https://artifacts.apis.io/cutback-coach/hosts/cutback-coach-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cutback-coach-hosts.yml
- group: other
  href: https://artifacts.apis.io/cutback-coach/vendors/cutback-coach-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cutback-coach-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sunnyside.co/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sunnyside.co/privacy/
- group: start
  title: ''
  type: Login
  url: https://app.sunnyside.co/login/phone
- group: company
  title: ''
  type: Blog
  url: https://www.sunnyside.co/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sunnyside.co/
- group: auth
  href: https://artifacts.apis.io/cutback-coach/security/cutback-coach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cutback-coach-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sunnyside.co/
- group: commercial
  href: https://artifacts.apis.io/cutback-coach/terms/cutback-coach-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cutback-coach-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cutback-coach/privacy/cutback-coach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cutback-coach-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cutback-coach/eligibility/cutback-coach-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cutback-coach-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cutback-coach/data-license/cutback-coach-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cutback-coach-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: Help site provides markdown docs but no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://help.sunnyside.co/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Sunnyside, formerly known as Cutback Coach, is a digital health company that helps people develop healthier relationships with alcohol. It offers behavior‑change tools, medication‑assisted programs, and a supportive online community, claiming to have helped over 600,000 users reduce their drinking by an average of 33%.
layout: provider
modified: '2026-10-12'
name: Cutback Coach
nav: Providers
network: true
overview: 'Cutback Coach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Digital Health, Alcohol, and Wellness.


  Cutback Coach''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cutback-coach/cutback-coach-2026-11-03T125924.png
security:
- kind: domain-security
  name: Cutback Coach Domain Security
  slug: cutback-coach-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cutback-coach
tags:
- Company
- Health
- Digital Health
- Alcohol
- Wellness
website: https://www.sunnyside.co/
---
