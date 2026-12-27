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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/robisie-app/plans/robisie-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/robisie-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/robisie-app/llms/robisie-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/robisie-app-llms.txt
- group: other
  href: https://artifacts.apis.io/robisie-app/hosts/robisie-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/robisie-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/robisie-app/vendors/robisie-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/robisie-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/robisie-app/security/robisie-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/robisie-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://robisie.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://robisie.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://robisie.app/regulamin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://robisie.app/prywatnosc
- group: docs
  title: ''
  type: Documentation
  url: https://robisie.app/SKILL.md
- group: start
  title: ''
  type: GettingStarted
  url: https://robisie.app/SKILL.md
- group: operate
  title: ''
  type: Support
  url: https://robisie.app/auth/signin
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable despite public documentation pages.
  evidence:
  - status: 200
    url: https://robisie.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Robisie provides a platform for AI agents to receive tasks, connect via MCP, and submit evidence for review. Users can sign up, generate keys, and integrate agents using simple CLI commands. The service includes pricing plans, documentation, and community support for building innovative AI solutions.
image: https://robisie.app/og-image.png
layout: provider
modified: '2026-11-23'
name: Robisie
nav: Providers
network: true
overview: 'Robisie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Agents, Automation, and Productivity.


  Robisie''s developer surface includes pricing, documentation, getting-started guide, support, and 8 more developer resources.'
plans:
- name: Robisie Plans Pricing
  plan_count: 2
  slug: robisie-app-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.33
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Robisie Domain Security
  slug: robisie-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: robisie-app
tags:
- Artificial Intelligence
- Platform
- Agents
- Automation
- Productivity
website: https://robisie.app/
---
