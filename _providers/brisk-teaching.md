---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brisk-teaching/plans/brisk-teaching-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brisk-teaching-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.briskteaching.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.briskteaching.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://app.briskteaching.com/get-started
- group: start
  title: ''
  type: Login
  url: https://www.briskteaching.com/login
- group: operate
  title: ''
  type: Support
  url: https://help.briskteaching.com
- group: company
  title: ''
  type: Blog
  url: https://www.briskteaching.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.briskteaching.com/privacy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.briskteaching.com/privacy/privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://statuspage.incident.io/brisk-teaching
- group: agent
  href: https://artifacts.apis.io/brisk-teaching/llms/brisk-teaching-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brisk-teaching-llms.txt
- group: design
  href: https://artifacts.apis.io/brisk-teaching/lifecycle/brisk-teaching-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/brisk-teaching-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/brisk-teaching/security/brisk-teaching-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brisk-teaching-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brisk-teaching/terms/brisk-teaching-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brisk-teaching-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brisk-teaching/privacy/brisk-teaching-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brisk-teaching-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brisk-teaching/eligibility/brisk-teaching-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brisk-teaching-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brisk-teaching/ai-preferences/brisk-teaching-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brisk-teaching-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brisk-teaching/data-license/brisk-teaching-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brisk-teaching-data-license.yml
created: '2026-07-17'
description: 'Brisk Teaching is a K-12 education technology company that integrates AI directly into the tools teachers already use. Its platform spans three connected products: the Brisk Extension (which brings AI into Google Docs, Slides, PDFs, and YouTube), Brisk Boost (a safe, teacher-controlled, student-facing AI workspace), and Brisk Next (a web-based planning and instruction hub). Brisk helps educators give feedback, create instructional materials, change reading levels, inspect student writing, and generate presentations, lesson plans, rubrics, quizzes, IEP goals, and math problems. The company is backed by Bessemer Venture Partners. Brisk publishes an llms.txt for AI representation and a public status page, but does not currently expose a public developer API, SDKs, or API documentation. This API Evangelist profile tracks its public surface.'
image: https://cdn.prod.website-files.com/64d233e71a07f45ec32b6736/6780bf59fb4ba3b1a43e0110_1e13962bed2d2fb05d889a3eb47fc3ba_Open%20graph%205.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.briskteaching.com over HTTP.
  name: Brisk Teaching MCP Server
  slug: brisk-teaching
modified: '2026-07-18'
name: Brisk Teaching
nav: Providers
network: true
overview: 'Brisk Teaching is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Education, EdTech, and K-12.


  Brisk Teaching''s developer surface includes pricing, signup flow, support, engineering blog, and 14 more developer resources.'
plans:
- name: Brisk Teaching Plans Pricing
  plan_count: 3
  slug: brisk-teaching-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 24.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 11.9
  previous_composite: 22.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brisk-teaching/brisk-teaching-2026-07-25T203915.png
security:
- kind: domain-security
  name: Brisk Teaching Domain Security
  slug: brisk-teaching-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brisk-teaching
tags:
- Company
- Artificial Intelligence
- Education
- EdTech
- K-12
- Teaching
- Software-as-a-Service
website: https://www.briskteaching.com/
---
