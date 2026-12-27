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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Koruvai provides a shared AI layer for companies, enabling team-wide AI agents that learn from collective knowledge.
  name: Koruvai API
  slug: api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/koruvai-com/plans/koruvai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/koruvai-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/koruvai-com/llms/koruvai-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/koruvai-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/koruvai-com/well-known/koruvai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/koruvai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/koruvai-com/hosts/koruvai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/koruvai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/koruvai-com/vendors/koruvai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/koruvai-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://koruvai.com/login
- group: auth
  href: https://artifacts.apis.io/koruvai-com/security/koruvai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/koruvai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://koruvai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://koruvai.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://koruvai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://koruvai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://koruvai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://koruvai.com/security
coverage:
  checked: '2026-11-14'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://koruvai.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: Koruvai provides a shared AI layer for companies, enabling team-wide AI agents that learn from collective knowledge. The platform offers tools for skill sharing, automated note taking, and intelligent assistance, helping teams collaborate more efficiently with AI-driven insights and automation across development, review, and operations workflows.
image: https://koruvai.com/brand/og.png
layout: provider
modified: '2026-11-14'
name: Koruvai
nav: Providers
network: true
overview: 'Koruvai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Automation, Teamware, and Productivity.


  Koruvai''s developer surface includes documentation, pricing, support, and 10 more developer resources.'
plans:
- name: Koruvai Plans Pricing
  plan_count: 3
  slug: koruvai-com-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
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
screenshot: https://apis.io/screenshots/koruvai-com/koruvai-com-2026-12-08T223404.png
security:
- kind: domain-security
  name: Koruvai Domain Security
  slug: koruvai-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: koruvai-com
tags:
- Artificial Intelligence
- Collaboration
- Automation
- Teamware
- Productivity
website: https://koruvai.com/
---
