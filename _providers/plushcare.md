---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: operate
  href: https://artifacts.apis.io/plushcare/rate-limits/plushcare-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plushcare-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/plushcare/security/plushcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plushcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plushcare.com/
- group: operate
  title: ''
  type: Support
  url: https://support.plushcare.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://plushcare.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plushcare.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plushcare.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plushcare.com/membership
- group: start
  title: ''
  type: Login
  url: https://my.plushcare.com/login
- group: commercial
  href: https://artifacts.apis.io/plushcare/plans/plushcare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plushcare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plushcare/conformance/plushcare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plushcare-conformance.yml
- group: auth
  href: https://artifacts.apis.io/plushcare/conformance/plushcare-conformance.yml
  title: ''
  type: Compliance
  url: conformance/plushcare-conformance.yml
- group: design
  href: https://artifacts.apis.io/plushcare/lifecycle/plushcare-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plushcare-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/plushcare/llms/plushcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plushcare-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plushcare/terms/plushcare-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plushcare-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plushcare/privacy/plushcare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plushcare-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plushcare/eligibility/plushcare-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plushcare-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plushcare/ai-preferences/plushcare-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plushcare-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plushcare/data-license/plushcare-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plushcare-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: PlushCare ships only an end-user telehealth product; the single live API host, api.plushcare.com, is the patient app's own Django REST Framework backend whose router root advertises one collection (/users/) that returns 403 anonymously, and every schema path on it (/openapi.json, /swagger.json, /schema/, /docs, /redoc) returns 404, with no developer portal, docs host, SDK or package anywhere.
  evidence:
  - status: 200
    url: https://api.plushcare.com/
  - status: 403
    url: https://api.plushcare.com/users/
  - status: 404
    url: https://api.plushcare.com/openapi.json
  - status: 404
    url: https://developer.plushcare.com/
  - status: 404
    url: https://docs.plushcare.com/
  - status: 404
    url: https://plushcare.com/developers
  - status: 404
    url: https://plushcare.com/.well-known/agent-card.json
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'PlushCare is a direct-to-consumer telehealth and virtual primary care service that connects patients with board-certified physicians for online doctor visits, available 24/7 across all 50 US states. Services include online prescriptions and refills, urgent care video visits, mental health care and therapy, weight-loss management including GLP-1 medications, chronic disease management, pediatric and preventive care, and sexual health. Founded in 2014 in San Francisco by Dr. James Wantuck and Ryan McQuaid, PlushCare accepts most major insurance and sells a $19.99/month patient membership. Ownership has changed three times: Accolade acquired PlushCare in 2021, Transcarent acquired Accolade in 2025, and effective 2026-07-31 PlushCare, Inc. became a subsidiary of Fabric Labs, Inc. As a consumer telehealth service, PlushCare publishes no public developer API, developer portal, API reference, SDK, MCP server or agent card; its one live API host, api.plushcare.com, is the patient app''s
  own private Django REST Framework backend and returns 403 anonymously. This profile captures its public web, pricing, compliance and domain-security surface.'
image: https://plushcare.com/hubfs/Logos/logo-plushcare.svg
layout: provider
modified: '2026-08-15'
name: PlushCare
nav: Providers
network: true
overview: 'PlushCare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Telehealth, Healthcare, and Primary Care.


  PlushCare''s developer surface includes support, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: PlushCare Plans Pricing
  plan_count: 1
  slug: plushcare-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: PlushCare Rate Limits
  slug: plushcare-rate-limits
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 12.1
      score: 17.0
      weight: 0.15
    base: 24.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa-cpra
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plushcare/plushcare-2026-09-02T151551.png
security:
- kind: domain-security
  name: PlushCare Domain Security
  slug: plushcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plushcare
tags:
- Company
- Health
- Telehealth
- Healthcare
- Primary Care
- Digital Health
- Mental Health
- Virtual Care
- Consumer Health
website: https://plushcare.com/
---
