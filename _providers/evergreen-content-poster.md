---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- group: commercial
  href: https://artifacts.apis.io/evergreen-content-poster/plans/evergreen-content-poster-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evergreen-content-poster-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evergreen-content-poster/llms/evergreen-content-poster-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evergreen-content-poster-llms.txt
- group: other
  href: https://artifacts.apis.io/evergreen-content-poster/hosts/evergreen-content-poster-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evergreen-content-poster-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.evergreen.so/company-values/trust
- group: start
  title: ''
  type: Login
  url: https://app.evergreen.so/login
- group: other
  title: ''
  type: Leadership
  url: https://www.evergreen.so/employee-recognition-messages/leadership
- group: auth
  href: https://artifacts.apis.io/evergreen-content-poster/security/evergreen-content-poster-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evergreen-content-poster-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evergreen.so/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.evergreen.so/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.evergreen.so/blog
- group: operate
  title: ''
  type: Support
  url: https://www.evergreen.so/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evergreen.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evergreen.so/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.evergreen.so/schedule-a-demo
- group: commercial
  href: https://artifacts.apis.io/evergreen-content-poster/terms/evergreen-content-poster-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evergreen-content-poster-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evergreen-content-poster/privacy/evergreen-content-poster-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evergreen-content-poster-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evergreen-content-poster/eligibility/evergreen-content-poster-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evergreen-content-poster-eligibility.yml
coverage:
  checked: '2026-10-26'
  detail: Evergreen Content Poster does not provide a public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.evergreen.so/
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: Evergreen Content Poster provides a peer‑to‑peer employee recognition platform that helps teams celebrate achievements while planting trees to support the environment. The SaaS solution integrates with workplace tools like Slack and Microsoft Teams, offering features such as recognition badges, analytics, and a purpose‑driven mission to improve workplace culture and sustainability. It targets organizations seeking to boost engagement, reduce turnover, and contribute to ESG goals through a simple, scalable service.
image: https://www.evergreen.so/marketing/og/evergreen-so-meta-image-fdd6cf.jpg
layout: provider
modified: '2026-10-26'
name: Evergreen Content Poster
nav: Providers
network: true
overview: 'Evergreen Content Poster is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Employee Recognition, Software-as-a-Service, ESG, and Workplace Culture.


  Evergreen Content Poster''s developer surface includes pricing, engineering blog, support, getting-started guide, and 13 more developer resources.'
plans:
- name: Evergreen Content Poster Plans Pricing
  plan_count: 1
  slug: evergreen-content-poster-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 23.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.17
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 23.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evergreen-content-poster/evergreen-content-poster-2026-11-03T131656.png
security:
- kind: domain-security
  name: Evergreen Content Poster Domain Security
  slug: evergreen-content-poster-domain-security
  summary_line: TLSv1.3 · HSTS
slug: evergreen-content-poster
tags:
- Company
- Employee Recognition
- Software-as-a-Service
- ESG
- Workplace Culture
website: https://evergreen.so/
---
