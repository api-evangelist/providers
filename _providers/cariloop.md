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
- group: other
  href: https://artifacts.apis.io/cariloop/hosts/cariloop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cariloop-hosts.yml
- group: other
  href: https://artifacts.apis.io/cariloop/vendors/cariloop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cariloop-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cariloop.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cariloop.com/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://cariloop.com/news
- group: company
  title: ''
  type: Blog
  url: https://cariloop.com/blog
- group: auth
  href: https://artifacts.apis.io/cariloop/security/cariloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cariloop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cariloop.com
- group: commercial
  href: https://artifacts.apis.io/cariloop/terms/cariloop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cariloop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cariloop/privacy/cariloop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cariloop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cariloop/eligibility/cariloop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cariloop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cariloop/ai-preferences/cariloop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cariloop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cariloop/data-license/cariloop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cariloop-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found at api.cariloop.com.
  evidence:
  - status: 404
    url: https://api.cariloop.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Cariloop provides a Caregiver Support Platform that helps employers offer backup care benefits and guidance to employees managing caregiving responsibilities. The solution includes expert tools, flexible support, and resources to enable working caregivers to manage care with confidence, improving employee wellbeing and retention.
image: https://cariloop.com/wp-content/uploads/2023/06/7f53adbc-2f7d-4b9e-86a0-39eec3fca0aa-1.png
layout: provider
modified: '2026-10-07'
name: Cariloop
nav: Providers
network: true
overview: 'Cariloop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Caregiving, Employee Benefits, Back-Up Care, Caregiver Support Platform, and Coaching.


  Cariloop''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cariloop/cariloop-2026-11-03T123353.png
security:
- kind: domain-security
  name: Cariloop Domain Security
  slug: cariloop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cariloop
tags:
- Caregiving
- Employee Benefits
- Back-Up Care
- Caregiver Support Platform
- Coaching
- Employer Solutions
website: https://cariloop.com
---
