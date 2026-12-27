---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
    agent_skills: documented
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
  score: 36.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://app.bravabase.ai
  baseurl_source: declared
  description: bravabase API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: bravabase API
  slug: bravabase-ai-api
- description: Official hosted remote MCP server over Streamable HTTP that lets AI assistants inspect campaigns, leads and dated buying signals, enrich verified work emails and phones, read inbox replies, and prepar
  name: bravabase MCP Server
  slug: bravabase-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/bravabase-ai/mcp/bravabase-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bravabase-ai-tool-crosswalk.yml
- group: commercial
  href: https://artifacts.apis.io/bravabase-ai/plans/bravabase-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bravabase-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bravabase-ai/rules/bravabase-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/bravabase-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/bravabase-ai/vocabulary/bravabase-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bravabase-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bravabase-ai/conformance/bravabase-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bravabase-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bravabase-ai/llms/bravabase-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bravabase-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/bravabase-ai/mcp/bravabase-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bravabase-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bravabase-ai/well-known/bravabase-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bravabase-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/bravabase-ai/hosts/bravabase-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bravabase-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/bravabase-ai/vendors/bravabase-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bravabase-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bravabase-ai/security/bravabase-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bravabase-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bravabase.ai
- group: docs
  title: ''
  type: Documentation
  url: https://bravabase.ai/docs/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://bravabase.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://bravabase.ai/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.bravabase.ai/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bravabase.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bravabase.ai/terms/
created: '2026-11-29'
description: bravabase offers Brava, an AI‑powered sales assistant that automatically discovers B2B leads ready to buy, extracts work emails and phone numbers, and drafts personalized outreach for approval. The platform provides a free 7‑day trial, tiered per‑user pricing, and integrates with AI tools such as Claude, ChatGPT, Gemini, Cursor, and VS Code via its MCP server. It emphasizes privacy‑first lead generation, credit‑based usage for contact enrichment, and a web‑based interface for managing pipelines, enabling sales teams to efficiently find, qualify, and engage prospects with AI‑generated messaging.
image: https://bravabase.ai/assets/bravabase-og.png?v=f2742e4cf3
layout: provider
mcp_servers:
- description: 'Official hosted remote MCP server (Streamable HTTP, stateless) that lets Claude, ChatGPT, Gemini, Cursor, Claude Code and VS Code work a bravabase workspace -- campaigns, leads, dated buying signals, '
  name: bravabase MCP Server
  slug: bravabase-mcp-server
modified: '2026-12-06'
name: bravabase
nav: Providers
network: true
overview: 'bravabase is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Sales, Lead Generation, B2B, and Automation.


  The bravabase catalog on APIs.io includes 1 Spectral governance ruleset.


  bravabase''s developer surface includes documentation, pricing, engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: bravabase Plans Pricing
  plan_count: 1
  slug: bravabase-ai-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: bravabase API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: bravabase-ai-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 28.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 18.6
    discoverability: 81.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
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
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: bravabase Domain Security
  slug: bravabase-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: bravabase-mcp
  slug: bravabase-ai-mcp
  url: https://artifacts.apis.io/bravabase-ai/skills/bravabase-ai-mcp.md
slug: bravabase-ai
tags:
- Artificial Intelligence
- Sales
- Lead Generation
- B2B
- Automation
- Company
website: https://bravabase.ai
---
