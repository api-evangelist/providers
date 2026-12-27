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
- group: commercial
  href: https://artifacts.apis.io/ohai/plans/ohai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ohai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ohai/hosts/ohai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ohai-hosts.yml
- group: build
  href: https://artifacts.apis.io/ohai/integrations/ohai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ohai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/ohai/security/ohai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ohai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ohai.ai
- group: company
  title: ''
  type: Blog
  url: https://www.ohai.ai/blog/
- group: start
  title: ''
  type: Login
  url: https://www.ohai.ai/login/
- group: start
  title: ''
  type: SignUp
  url: https://www.ohai.ai/signup/alpha
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ohai.ai/how-it-works/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ohai.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ohai.ai/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ohaidotai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.ohai.ai/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Ohai sells a consumer household-assistant app (iOS, Android, SMS, email) and its site, sitemap and Strapi CMS host expose no developer docs, API reference or machine-readable contract; the only machine surfaces are the app's own login and onboarding pages.
  evidence:
  - status: 200
    url: https://www.ohai.ai
  - status: 200
    url: https://cms.ohai.ai/api/sitemap/index.xml
  - status: 200
    url: https://www.ohai.ai/how-it-works/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ohai offers a text‑based AI household assistant that helps families coordinate calendars, to‑dos, meals, emails and documents. It syncs multiple calendars, creates digital events from unstructured messages, and provides shared task and meal planning tools. The service is sold directly to households and families seeking to reduce the mental load of daily coordination.
image: https://www.ohai.ai/images/social/home-page.png
layout: provider
modified: '2026-12-23'
name: Ohai
nav: Providers
network: true
overview: 'Ohai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Calendar, Meal Planning, Family Coordination, and AI Assistant.


  Ohai''s developer surface includes engineering blog, signup flow, pricing, and 10 more developer resources.'
plans:
- name: Ohai Plans Pricing
  plan_count: 3
  slug: ohai-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Ohai Rate Limits
  slug: ohai-rate-limits
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 17.9
      score: 13.3
      weight: 0.15
    base: 16.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ohai Domain Security
  slug: ohai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ohai
tags:
- Calendar
- Meal Planning
- Family Coordination
- AI Assistant
website: https://www.ohai.ai
---
