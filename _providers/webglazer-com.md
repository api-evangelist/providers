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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: API for WebGlazer brand monitoring platform, documented at the WebGlazer Docs site.
  name: WebGlazer API
  slug: webglazer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/webglazer-com/plans/webglazer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/webglazer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/webglazer-com/llms/webglazer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/webglazer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/webglazer-com/mcp/webglazer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/webglazer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/webglazer-com/well-known/webglazer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/webglazer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/webglazer-com/hosts/webglazer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/webglazer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/webglazer-com/vendors/webglazer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/webglazer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://webglazer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://webglazer.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://webglazer.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://webglazer.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://webglazer.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/webglazer-com/security/webglazer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/webglazer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://webglazer.com
- group: docs
  title: ''
  type: Documentation
  url: https://webglazer.com/docs/integrations/mcp
coverage:
  checked: '2026-11-26'
  detail: Documentation is accessible but no machine‑readable API contract (OpenAPI/AsyncAPI/GraphQL) was found.
  evidence:
  - status: 200
    url: https://webglazer.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: WebGlazer provides an AI brand monitoring platform that tracks how AI assistants such as ChatGPT, Perplexity, Gemini, Google AI Mode, and Bing AI Mode mention and recommend a brand. It shows visibility metrics, sentiment, competitor recommendations, and citation sources for brands and agencies to improve their AI‑driven presence.
image: https://webglazer.com/webglazer-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at webglazer-mcp-56836240603.europe-west1.run.app requiring OAuth.
  name: WebGlazer MCP Server
  slug: webglazer-com-mcp-yml
modified: '2026-11-10'
name: WebGlazer
nav: Providers
network: true
overview: 'WebGlazer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Brand Monitoring, AI Visibility, Brands, Agencies, and AI Search.


  WebGlazer''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 10 more developer resources.'
plans:
- name: WebGlazer Plans Pricing
  plan_count: 4
  slug: webglazer-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.8
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.8
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WebGlazer Domain Security
  slug: webglazer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: webglazer-com
tags:
- AI Brand Monitoring
- AI Visibility
- Brands
- Agencies
- AI Search
- Dashboards
website: https://webglazer.com
---
