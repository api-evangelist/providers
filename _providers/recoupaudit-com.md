---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Recoup provides AI-powered audit services for Shopify brands, with a public developer guide.
  name: Recoup API
  slug: recoup-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/recoupaudit-com/plans/recoupaudit-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/recoupaudit-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/recoupaudit-com/llms/recoupaudit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/recoupaudit-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/recoupaudit-com/mcp/recoupaudit-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/recoupaudit-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/recoupaudit-com/well-known/recoupaudit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/recoupaudit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/recoupaudit-com/hosts/recoupaudit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recoupaudit-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://recoupaudit.com/security/
- group: docs
  title: ''
  type: Documentation
  url: https://recoupaudit.com/guides/how-to-audit-ai-support-agent-refunds/
- group: auth
  href: https://artifacts.apis.io/recoupaudit-com/security/recoupaudit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recoupaudit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recoupaudit.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://recoupaudit.com/audit/
- group: commercial
  title: ''
  type: Pricing
  url: https://recoupaudit.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://recoupaudit.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://recoupaudit.com/privacy/
coverage:
  checked: '2026-11-22'
  detail: Documentation pages are served as HTML rendered by JavaScript, with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://recoupaudit.com/guides/how-to-audit-ai-support-agent-refunds/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Recoup provides AI-powered audit services for Shopify brands, verifying that refunds promised by AI support agents are actually processed. The platform integrates with Shopify, Stripe, and major help desk tools like Gorgias, Intercom, and Zendesk to track refund tickets, detect missing or duplicate refunds, and ensure compliance with refund policies. Users can run a free audit directly in the browser without signing up, and the service offers detailed reports on refund activity, helping businesses maintain financial integrity and improve customer support operations.
image: https://recoupaudit.com/assets/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at recoupaudit.com.
  name: Recoup MCP Server
  slug: recoupaudit-com-mcp-yml
modified: '2026-11-22'
name: Recoup
nav: Providers
network: true
overview: 'Recoup is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Refund, Audit, Shopify, and E-Commerce.


  Recoup''s developer surface includes documentation, getting-started guide, pricing, and 10 more developer resources.'
plans:
- name: Recoup Plans Pricing
  plan_count: 4
  slug: recoupaudit-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 22.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 22.0
  provenance:
    mcp: first-party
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
security:
- kind: domain-security
  name: Recoup Domain Security
  slug: recoupaudit-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: recoupaudit-com
tags:
- Artificial Intelligence
- Refund
- Audit
- Shopify
- E-Commerce
- Automation
website: https://recoupaudit.com/
---
