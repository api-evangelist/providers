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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sainapse.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/sainapse/plans/sainapse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sainapse-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sainapse.ai/blog
- group: auth
  href: https://artifacts.apis.io/sainapse/security/sainapse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sainapse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sainapse.ai/
- group: operate
  title: ''
  type: Support
  url: https://bayestree.com/contact-us
- group: company
  title: ''
  type: Careers
  url: https://bayestree.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sainapse
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sainapseai
- group: auth
  href: https://artifacts.apis.io/sainapse/conformance/sainapse-conformance.yml
  title: ''
  type: Compliance
  url: conformance/sainapse-conformance.yml
- group: design
  href: https://artifacts.apis.io/sainapse/conformance/sainapse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sainapse-conformance.yml
created: '2026-07-17'
description: Sainapse, built by Bayestree Intelligence, is a unified, explainable AI engine for customer support, outreach, and operations that is embedded directly in an enterprise's environment. It connects to existing integrations to source real-time data for autonomous resolution, grounds every response in verified sources of data, and can act as an agent copilot (next best actions, suggested responses) or as an autonomous agent. Sainapse learns from human-in-the-loop corrections and evolving business rules, supports 220+ integrations, and is offered as a hosted service or deployed on-premises. It publishes SOC 2, HIPAA, ISO 27001, and GDPR compliance. Sainapse is an enterprise, demo-led product with no public self-serve API, developer portal, or machine-readable specification at this time.
image: https://framerusercontent.com/assets/4rXmFdrSY82YyZS8UOUbYkRR8.png
layout: provider
modified: '2026-10-06'
name: Sainapse
nav: Providers
network: true
overview: 'Sainapse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Customer Experience, and Support Automation.


  Sainapse''s developer surface includes pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Sainapse Plans Pricing
  plan_count: 3
  slug: sainapse-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 17.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sainapse/sainapse-2026-09-02T154306.png
security:
- kind: domain-security
  name: Sainapse Domain Security
  slug: sainapse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sainapse
tags:
- Company
- Artificial Intelligence
- Customer Service
- Customer Experience
- Support Automation
- Explainable AI
- AI Agents
- Enterprise AI
- Machine Learning
- Automation
website: https://www.sainapse.ai/
---
