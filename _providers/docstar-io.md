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
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Publish an API reference with a try-it playground, guides and your branding. Write it from code or import OpenAPI and Postman; get llms.txt, MCP and a CLI too.
  name: DocStar API
  slug: docstar-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/docstar-io/plans/docstar-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docstar-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/docstar-io/llms/docstar-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docstar-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/docstar-io/mcp/docstar-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/docstar-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/docstar-io/hosts/docstar-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/docstar-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/docstar-io/vendors/docstar-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/docstar-io-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docstar.io/help/integrations/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://docstar.io/help/ai-features/changelog
- group: auth
  href: https://artifacts.apis.io/docstar-io/security/docstar-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docstar-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://docstar.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.docstar.io/
- group: company
  title: ''
  type: Blog
  url: https://docstar.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://docstar.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docstar.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docstar.io/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docstar.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.docstar.io/login?intent=signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docstar.io/mcp/quickstart.md
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://docstar.io/mcp
  - status: 403
    url: https://developers.docstar.io/mcp
  - status: 403
    url: https://app.docstar.io/mcp
  - status: 200
    url: https://docstar.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: DocStar provides API documentation platform for people and AI agents, enabling developers to write docs from code and publish them as a synchronized docs site, llms.txt, hosted MCP server, and CLI. It aims to keep documentation in sync with code, offering a single source of truth for APIs, supporting AI agents to call APIs correctly, and offering features like pricing plans, white‑labeling, and analytics.
image: https://docstar.io/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at docstar.io.
  name: DocStar MCP Server
  slug: docstar-io-mcp-yml
modified: '2026-11-22'
name: DocStar
nav: Providers
network: true
overview: 'DocStar is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Documentation, AI Agents, MCP Server, CLI, and White Label.


  DocStar''s developer surface includes changelog, documentation, engineering blog, pricing, support, signup flow, getting-started guide, and 10 more developer resources.'
plans:
- name: DocStar Plans Pricing
  plan_count: 3
  slug: docstar-io-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.38
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DocStar Domain Security
  slug: docstar-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: docstar-io
tags:
- API Documentation
- AI Agents
- MCP Server
- CLI
- White Label
- OpenAPI export
- Developer Tools
website: https://docstar.io/
---
