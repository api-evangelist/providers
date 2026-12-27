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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Polt.ai provides an AI‑native transportation management system (TMS) with API access via its MCP endpoint.
  name: Polt TMS API
  slug: polt-tms-api
artifact_total: 4
asyncapis:
- description: ''
  name: Polt Ai Webhooks
  slug: polt-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/polt-ai/plans/polt-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polt-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/polt-ai/asyncapi/polt-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/polt-ai-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/polt-ai/llms/polt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polt-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/polt-ai/well-known/polt-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/polt-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/polt-ai/well-known/polt-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polt-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/polt-ai/hosts/polt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polt-ai-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://polt.ai/carrier-management-software
- group: auth
  href: https://artifacts.apis.io/polt-ai/security/polt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polt.ai
- group: docs
  title: ''
  type: Documentation
  url: https://polt.ai/blog/connect-claude-to-your-tms
- group: commercial
  title: ''
  type: Pricing
  url: https://polt.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://polt.ai/support
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://polt.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polt.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://polt.ai/blog
coverage:
  checked: '2026-11-18'
  detail: API documentation at https://tms.polt.ai returns HTML shells for spec URLs, no machine‑readable contract found.
  evidence:
  - status: 200
    url: https://tms.polt.ai/openapi.json
  - status: 200
    url: https://tms.polt.ai/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-18'
description: Polt.ai provides an AI‑native transportation management system (TMS) designed specifically for freight brokers and third‑party logistics providers (3PLs). The platform leverages large language models to automate workflow, optimize routing, and generate real‑time insights for freight operations. It offers tools such as freight margin calculators, bill‑of‑lading templates, and integration points for AI assistants like Claude and ChatGPT. Polt.ai aims to streamline freight brokerage processes, improve visibility, and reduce manual effort across the logistics supply chain.
image: https://framerusercontent.com/images/3GFZpzCgb0ZbIdz5lLYk2OakMzs.png
layout: provider
modified: '2026-11-18'
name: Polt.ai
nav: Providers
network: true
overview: 'Polt.ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Freight, Logistics, TMS, and Transportation.


  The Polt.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Polt.ai''s developer surface includes getting-started guide, documentation, pricing, support, engineering blog, and 10 more developer resources.'
plans:
- name: Polt.ai Plans Pricing
  plan_count: 3
  slug: polt-ai-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 35.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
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
  name: Polt.ai Domain Security
  slug: polt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polt-ai
tags:
- Artificial Intelligence
- Freight
- Logistics
- TMS
- Transportation
website: https://polt.ai
---
