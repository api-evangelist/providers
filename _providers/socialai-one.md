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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Social AI platform, providing access to store management, AI generation, and MCP features.
  name: Social AI API
  slug: social-ai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/socialai-one/plans/socialai-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/socialai-one-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/socialai-one/llms/socialai-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socialai-one-llms.txt
- group: agent
  href: https://artifacts.apis.io/socialai-one/well-known/socialai-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socialai-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/socialai-one/hosts/socialai-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/socialai-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/socialai-one/vendors/socialai-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/socialai-one-vendors.yml
- group: auth
  href: https://artifacts.apis.io/socialai-one/security/socialai-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socialai-one-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socialai.one/
- group: operate
  title: ''
  type: Support
  url: https://socialai.one/help
- group: company
  title: ''
  type: Blog
  url: https://socialai.one/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://socialai.one/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socialai.one/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socialai.one/privacy
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.socialai.one/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Social AI provides an AI‑powered platform for creating and managing online stores, group buying experiences, and digital storefronts. Users can launch a store in minutes using AI‑generated content, choose from templates, and integrate payment gateways without developer effort. The service includes AI chat, marketplace tools, and a buying‑group model where participants share costs and receive lay‑by options with no interest. Social AI also offers a full‑stack MCP for developers, including API access, webhooks, and AI generation via IDEs, targeting creators, businesses, and agencies.
layout: provider
modified: '2026-11-24'
name: Social AI
nav: Providers
network: true
overview: 'Social AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, E-Commerce, Platform, Store Builder, and Group Buying.


  Social AI''s developer surface includes support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Social AI Plans Pricing
  plan_count: 4
  slug: socialai-one-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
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
  name: Social AI Domain Security
  slug: socialai-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: socialai-one
tags:
- Artificial Intelligence
- E-Commerce
- Platform
- Store Builder
- Group Buying
website: https://socialai.one/
---
