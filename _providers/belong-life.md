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
  href: https://artifacts.apis.io/belong-life/hosts/belong-life-hosts.yml
  title: ''
  type: Hosts
  url: hosts/belong-life-hosts.yml
- group: other
  href: https://artifacts.apis.io/belong-life/vendors/belong-life-vendors.yml
  title: ''
  type: Vendors
  url: vendors/belong-life-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://belong.life/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://belong.life/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://belong.life/press/
- group: company
  title: ''
  type: Blog
  url: https://belong.life/blog/
- group: auth
  href: https://artifacts.apis.io/belong-life/security/belong-life-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/belong-life-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://belong.life
- group: commercial
  href: https://artifacts.apis.io/belong-life/terms/belong-life-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/belong-life-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/belong-life/privacy/belong-life-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/belong-life-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/belong-life/eligibility/belong-life-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/belong-life-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/belong-life/ai-preferences/belong-life-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/belong-life-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/belong-life/data-license/belong-life-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/belong-life-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: All attempted OpenAPI endpoints returned HTTP 500 and no machine‑readable spec was found.
  evidence:
  - status: 500
    url: https://belong.life/openapi.json
  - status: 500
    url: https://belong.life/openapi.yaml
  - status: 500
    url: https://belong.life/swagger.json
  - status: 500
    url: https://belong.life/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Belong.Life leverages AI and data to enhance patient engagement and healthcare outcomes, offering solutions for clinics, enterprises, pharma, hospitals, payers, and advertisers. Their platform includes AI-driven cancer mentoring, weight management, and health assistants, alongside clinical trial support and research tools, aiming to personalize care and improve decision-making across the health ecosystem.
image: https://belong.life/wp-content/uploads/2021/11/LOGO-icon.png
layout: provider
modified: '2026-09-27'
name: Belong.Life
nav: Providers
network: true
overview: 'Belong.Life is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Artificial Intelligence, Patient Engagement, Digital Health, and Company.


  Belong.Life''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 7.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/belong-life/belong-life-2026-10-11T101844.png
security:
- kind: domain-security
  name: Belong.Life Domain Security
  slug: belong-life-domain-security
  summary_line: TLSv1.3 · DMARC
slug: belong-life
tags:
- Health
- Artificial Intelligence
- Patient Engagement
- Digital Health
- Company
website: https://belong.life
---
