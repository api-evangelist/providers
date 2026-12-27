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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Shiny Gen AI platform, documented at https://shinygen.ai/docs
  name: Shiny Gen API
  slug: shiny-gen-api
- baseURL: https://api.shinygen.ai
  baseurl_source: declared
  description: 'Shiny Gen API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Shiny Gen API
  slug: shinygen-ai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/shinygen-ai/plans/shinygen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shinygen-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shinygen-ai/rules/shinygen-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/shinygen-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/shinygen-ai/vocabulary/shinygen-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shinygen-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/shinygen-ai/conformance/shinygen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shinygen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/shinygen-ai/llms/shinygen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shinygen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/shinygen-ai/mcp/shinygen-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shinygen-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shinygen-ai/well-known/shinygen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shinygen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/shinygen-ai/hosts/shinygen-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shinygen-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/shinygen-ai/vendors/shinygen-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shinygen-ai-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://shinygen.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://shinygen.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://shinygen.ai/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/shinygen-ai/security/shinygen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shinygen-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shinygen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://shinygen.ai/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shinygen.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shinygen.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://shinygen.ai/support
coverage:
  checked: '2026-11-24'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://shinygen.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Shiny Gen is an AI-powered platform that lets users create retro video game ROMs by describing a game in natural language. It supports multiple classic consoles such as Game Boy, Game Boy Advance, Nintendo 64, and others, offering export to playable ROM files for emulators or flash carts. The service includes a web-based editor, pricing tiers with gem-based usage, and integration with AI assistants like Claude and ChatGPT.
image: https://shinygen.ai/shiny_gen_ai_square_logo_med_res.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shinygen.ai.
  name: Shiny Gen MCP Server
  slug: shinygen-ai-mcp-yml
modified: '2026-11-24'
name: Shiny Gen
nav: Providers
network: true
overview: 'Shiny Gen is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Game Maker, retro games, and homebrew ROM.


  The Shiny Gen catalog on APIs.io includes 1 Spectral governance ruleset.


  Shiny Gen''s developer surface includes pricing, engineering blog, getting-started guide, documentation, support, and 13 more developer resources.'
plans:
- name: Shiny Gen Plans Pricing
  plan_count: 8
  slug: shinygen-ai-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Shiny Gen API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: shinygen-ai-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 27.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.3
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shiny Gen Domain Security
  slug: shinygen-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shinygen-ai
tags:
- AI Game Maker
- retro games
- homebrew ROM
website: https://shinygen.ai/
---
