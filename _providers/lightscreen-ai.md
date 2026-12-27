---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: build
  href: https://artifacts.apis.io/lightscreen-ai/integrations/lightscreen-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lightscreen-ai-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lightscreen-ai/plans/lightscreen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lightscreen-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lightscreen-ai/llms/lightscreen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightscreen-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/lightscreen-ai/hosts/lightscreen-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lightscreen-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/lightscreen-ai/security/lightscreen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightscreen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightscreen.ai
- group: company
  title: ''
  type: Blog
  url: https://lightscreen.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://lightscreen.ai/business
- group: start
  title: ''
  type: Login
  url: https://app.lightscreen.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightscreen.ai/privacy-policy.html
- group: operate
  title: ''
  type: Support
  url: mailto:team@lightscreen.ai
created: '2026-12-23'
description: Lightscreen (Lightscreen, Inc., lightscreen.ai) is a Y Combinator-backed AI recruiting copilot. It replaces keyword-based resume filtering with low-cost, high-signal first-round AI voice interviews, combined with resume screening and candidate sourcing. Candidates get rubric-based rankings, percentile scores, hire probabilities and retention predictions. It has solutions for frontline, healthcare, tech and call center hiring, integrates with applicant tracking systems, and charges a flat price based on company size.
image: https://lightscreen.ai/logo.svg
layout: provider
modified: '2026-12-23'
name: Lightscreen
nav: Providers
network: true
overview: 'Lightscreen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Hiring, and AI Interviews.


  Lightscreen''s developer surface includes engineering blog, getting-started guide, support, and 8 more developer resources.'
plans:
- name: Lightscreen Plans Pricing
  plan_count: 1
  slug: lightscreen-ai-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Lightscreen Rate Limits
  slug: lightscreen-ai-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 18.8
      score: 3.4
      weight: 0.15
    base: 16.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.19
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lightscreen Domain Security
  slug: lightscreen-ai-domain-security
  summary_line: TLSv1.3
slug: lightscreen-ai
tags:
- Company
- Artificial Intelligence
- Recruiting
- Hiring
- AI Interviews
- Resume Screening
- Human Resources
- Y Combinator
website: https://lightscreen.ai
---
