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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Auris provides payroll and HR APIs documented at the resources page.
  name: Auris API
  slug: auris-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/auris/llms/auris-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/auris-llms.txt
- group: auth
  href: https://artifacts.apis.io/auris/well-known/auris-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/auris-security.txt
- group: agent
  href: https://artifacts.apis.io/auris/well-known/auris-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/auris-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/auris/plans/auris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/auris-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/auris/security/auris-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/auris-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/auris/hosts/auris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/auris-hosts.yml
- group: other
  href: https://artifacts.apis.io/auris/vendors/auris-vendors.yml
  title: ''
  type: Vendors
  url: vendors/auris-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.auris.io/press/
- group: start
  title: ''
  type: Login
  url: https://www.auris.io/login/
- group: other
  title: ''
  type: Leadership
  url: https://www.auris.io/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/auris/security/auris-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/auris-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/auris/security/auris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/auris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.auris.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.auris.io/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.auris.io/resources/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.auris.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.auris.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.auris.io/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.auris.io/support/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.auris.io/get-started/
- group: commercial
  href: https://artifacts.apis.io/auris/terms/auris-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/auris-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/auris/privacy/auris-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/auris-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/auris/eligibility/auris-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/auris-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/auris/ai-preferences/auris-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/auris-ai-preferences.yml
coverage:
  checked: 2026-09-26
  detail: API documentation is only available as HTML pages; no machine‑readable OpenAPI/AsyncAPI spec was found despite probing common endpoints.
  evidence:
  - status: 0
    url: https://api.auris.io/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Auris provides cloud‑based payroll and HR solutions for small and medium‑size businesses. Its platform offers secure, compliant payroll processing, benefits administration, time tracking, hiring tools, and integrated tax compliance, all backed by real‑human support. The service aims to simplify workforce management, reduce administrative overhead, and ensure regulatory adherence for growing companies.
image: https://dae142b6.delivery.rocketcdn.me/wp-content/uploads/auris-featured.jpg
layout: provider
modified: '2026-09-26'
name: Auris
nav: Providers
network: true
overview: 'Auris is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payroll, Human Resources, Software-as-a-Service, and Small Business.


  Auris'' developer surface includes documentation, engineering blog, pricing, support, getting-started guide, and 19 more developer resources.'
plans:
- name: Auris Plans Pricing
  plan_count: 3
  slug: auris-plans-pricing
random_paper: 28
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 18.8
      score: 26.3
      weight: 0.15
    base: 29.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.7
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 30.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/auris/auris-2026-10-11T100857.png
security:
- kind: domain-security
  name: Auris Domain Security
  slug: auris-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Auris Vulnerability Disclosure
  slug: auris-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: auris
tags:
- Company
- Payroll
- Human Resources
- Software-as-a-Service
- Small Business
website: https://www.auris.io
---
