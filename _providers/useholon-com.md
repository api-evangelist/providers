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
- description: Holon provides a platform for marketing agencies to run AI agents with client‑specific rules, budgets, and approvals.
  name: Holon API
  slug: holon-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/useholon-com/plans/useholon-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/useholon-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/useholon-com/llms/useholon-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useholon-com-llms.txt
- group: other
  href: https://artifacts.apis.io/useholon-com/hosts/useholon-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/useholon-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/useholon-com/vendors/useholon-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/useholon-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://useholon.com/security
- group: auth
  href: https://artifacts.apis.io/useholon-com/security/useholon-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useholon-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://useholon.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://useholon.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useholon.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useholon.com/terms
- group: commercial
  title: ''
  type: Legal
  url: https://useholon.com/legal
created: '2026-11-27'
description: Holon provides a platform for marketing agencies to run AI agents under client‑specific rules, budgets, and approvals. Each client receives a unique key, a monthly AI spend budget, and customizable approval workflows. The system runs on the agency’s own infrastructure, ensuring data stays on‑premise while integrating with tools like Claude, n8n, Make, Zapier, and custom scripts. Holon offers tiered licensing based on the number of managed clients, with no usage fees, and includes detailed reporting, security controls, and compliance features.
image: https://useholon.com/og/index.png
layout: provider
modified: '2026-11-27'
name: Holon
nav: Providers
network: true
overview: 'Holon is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Marketing Agencies, and Budget Control.


  Holon''s developer surface includes pricing, legal docs, and 9 more developer resources.'
plans:
- name: Holon Plans Pricing
  plan_count: 5
  slug: useholon-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Holon Domain Security
  slug: useholon-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: useholon-com
tags:
- AI Agents
- Marketing Agencies
- Budget Control
website: https://useholon.com/
---
