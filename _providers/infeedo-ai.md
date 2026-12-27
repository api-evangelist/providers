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
api_count: 1
apis:
- description: API not publicly documented; no machine‑readable contract discovered.
  name: inFeedo API
  slug: infeedo-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.infeedo.ai/
- group: agent
  href: https://artifacts.apis.io/infeedo-ai/llms/infeedo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infeedo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/infeedo-ai/well-known/infeedo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infeedo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/infeedo-ai/hosts/infeedo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infeedo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/infeedo-ai/vendors/infeedo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infeedo-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.infeedo.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.infeedo.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.infeedo.ai/blog
- group: auth
  href: https://artifacts.apis.io/infeedo-ai/security/infeedo-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/infeedo-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/infeedo-ai/security/infeedo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infeedo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infeedo.ai
created: '2026-12-17'
description: inFeedo AI™ offers a Conversational People Experience Platform that leverages agentic AI to continuously listen to employee sentiment, automate HR operations, and provide predictive people analytics. The platform includes pulse surveys, engagement dashboards, AI‑summarized insights, and workflow automation to help organizations reduce attrition, improve engagement, and turn employee data into actionable business outcomes.
image: https://www.infeedo.ai/hubfs/inFeedo.ai-2.png
layout: provider
modified: '2026-12-17'
name: inFeedo AI
nav: Providers
network: true
overview: 'inFeedo AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Experience, Artificial Intelligence, and Engagement.


  inFeedo AI''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 18.8
      score: 10.3
      weight: 0.15
    base: 12.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: inFeedo AI Domain Security
  slug: infeedo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: inFeedo AI Trust Center
  slug: infeedo-ai-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: infeedo-ai
tags:
- Company
- Human Resources
- Employee Experience
- Artificial Intelligence
- Engagement
website: https://infeedo.ai
---
