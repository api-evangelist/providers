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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/promptui-co/plans/promptui-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/promptui-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/promptui-co/llms/promptui-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/promptui-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/promptui-co/mcp/promptui-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/promptui-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/promptui-co/well-known/promptui-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/promptui-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/promptui-co/hosts/promptui-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/promptui-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/promptui-co/vendors/promptui-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/promptui-co-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.promptui.co/sign-up?redirect_url=%2F%3Fonboarding%3Dtrue
- group: auth
  href: https://artifacts.apis.io/promptui-co/security/promptui-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/promptui-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.promptui.co/
- group: docs
  title: ''
  type: Documentation
  url: https://www.promptui.co/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.promptui.co/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.promptui.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.promptui.co/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.promptui.co/blog
created: '2026-11-21'
description: PromptUI provides an all‑in‑one platform that builds websites and apps, creates posts, images and ads, and even answers calls for businesses. It combines tech and marketing tools so teams can grow and operate without hiring separate staff. Users can start for free, get credits, and upgrade to paid plans for advanced features.
image: https://www.promptui.co/api/og
layout: provider
mcp_servers:
- description: Remote MCP server at www.promptui.co.
  name: PromptUI MCP Server
  slug: promptui-co-mcp-yml
modified: '2026-11-21'
name: PromptUI
nav: Providers
network: true
overview: 'PromptUI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Platform and AI Receptionist.


  PromptUI''s developer surface includes signup flow, documentation, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: PromptUI Plans Pricing
  plan_count: 4
  slug: promptui-co-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PromptUI Domain Security
  slug: promptui-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: promptui-co
tags:
- AI Platform
- AI Receptionist
website: https://www.promptui.co/
---
