---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Agoria Agentic Access
  operation_count: 1
  slug: agoria-studio-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://agoria.studio
  baseurl_source: declared
  conformant_ops: 0
  description: The Search API from Agoria — 1 operation(s) for search.
  name: Agoria Search API
  slug: agoria-studio-search-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/agoria-studio/agentic-access/agoria-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agoria-studio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agoria-studio/rules/agoria-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/agoria-studio-rules.yml
- group: agent
  href: https://artifacts.apis.io/agoria-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agoria-studio/conformance/agoria-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agoria-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agoria-studio/llms/agoria-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agoria-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/agoria-studio/mcp/agoria-studio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agoria-studio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agoria-studio/well-known/agoria-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agoria-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/agoria-studio/hosts/agoria-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agoria-studio-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agoria.studio/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://agoria.studio/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://agoria.studio/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://agoria.studio/i/demo-currentia-energy%2Fservice%3Asolar-feed-in-setup
- group: auth
  href: https://artifacts.apis.io/agoria-studio/security/agoria-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agoria-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agoria.studio/
- group: other
  href: https://artifacts.apis.io/agoria-studio/privacy/agoria-studio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agoria-studio-privacy-policy.yml
created: '2026-11-01'
description: Agoria provides an AI-powered platform that transforms businesses into live, verified interfaces for AI assistants like ChatGPT, Claude, and Gemini. By aggregating data, pricing, and availability, Agoria enables assistants to accurately quote prices, schedule bookings, and present up‑to‑date information. The service includes a free AI readiness audit, multiple pricing tiers, and tools for businesses to manage their AI visibility across major conversational agents.
image: https://agoria.studio/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at agoria.studio.
  name: Agoria MCP Server
  slug: agoria-studio-mcp-yml
modified: '2026-11-01'
name: Agoria
nav: Providers
network: true
overview: 'Agoria publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Search API. Tagged areas include Artificial Intelligence, Business, Platform, Commerce, and Automation.


  The Agoria catalog on APIs.io includes 1 Spectral governance ruleset.


  Agoria''s developer surface includes pricing, documentation, getting-started guide, and 12 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Agoria API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: agoria-studio-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 29.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 40.7
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agoria-studio/agoria-studio-2026-12-08T091945.png
security:
- kind: domain-security
  name: Agoria Domain Security
  slug: agoria-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: search
  slug: agoria-studio-search
  url: https://artifacts.apis.io/agoria-studio/skills/agoria-studio-search.md
slug: agoria-studio
tags:
- Artificial Intelligence
- Business
- Platform
- Commerce
- Automation
website: https://agoria.studio/
---
