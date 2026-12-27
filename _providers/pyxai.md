---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  href: https://artifacts.apis.io/pyxai/plans/pyxai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyxai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/pyxai/hosts/pyxai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pyxai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pyxai/security/pyxai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyxai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pyxai.com
- group: start
  title: ''
  type: Login
  url: https://app.pyxai.com/login
- group: start
  title: ''
  type: SignUp
  url: https://app.pyxai.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pyxai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.pyxai.com/terms-of-use
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pyxai.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.pyxai.com/request/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pyxai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: Pyxai sells a web-app soft-skills hiring assessment (app.pyxai.com) with request-a-package pricing; its site links no docs, API, llms.txt or developer pages, and /docs, /api and /integrations all return 404.
  evidence:
  - status: 200
    url: https://www.pyxai.com
  - status: 404
    url: https://www.pyxai.com/docs
  - status: 404
    url: https://www.pyxai.com/api
  - status: 200
    url: https://www.pyxai.com/pricing
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pyxai provides soft‑skill and culture analytics assessments for employers. It uses job simulations and video‑based evaluations to identify intangible skills that predict long‑term job success, helping organizations improve hiring decisions, increase employee retention, and reduce recruiting costs.
image: https://www.pyxai.com/favicon/apple-touch-icon.png?v3.012
layout: provider
modified: '2026-12-23'
name: Pyxai
nav: Providers
network: true
overview: 'Pyxai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Soft Skills, Culture Analytics, Recruiting, Talent Assessment, and Employee Retention.


  Pyxai''s developer surface includes signup flow, pricing, support, and 8 more developer resources.'
plans:
- name: Pyxai Plans Pricing
  plan_count: 2
  slug: pyxai-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pyxai Domain Security
  slug: pyxai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pyxai
tags:
- Soft Skills
- Culture Analytics
- Recruiting
- Talent Assessment
- Employee Retention
website: https://www.pyxai.com
---
