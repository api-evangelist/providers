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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Prepublish AI script analysis and policy checks
  name: Prepublish AI API
  slug: prepublish-ai-api-2
- description: 'Prepublish AI API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: Prepublish AI API
  slug: prepublish-ai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/prepublish-ai/plans/prepublish-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prepublish-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/prepublish-ai/rules/prepublish-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/prepublish-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/prepublish-ai/vocabulary/prepublish-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prepublish-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/prepublish-ai/conformance/prepublish-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prepublish-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/prepublish-ai/llms/prepublish-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prepublish-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/prepublish-ai/mcp/prepublish-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prepublish-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/prepublish-ai/hosts/prepublish-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prepublish-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/prepublish-ai/vendors/prepublish-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prepublish-ai-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://prepublish.ai/press
- group: start
  title: ''
  type: Login
  url: https://prepublish.ai/login
- group: auth
  href: https://artifacts.apis.io/prepublish-ai/security/prepublish-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prepublish-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prepublish.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://prepublish.ai/guides
- group: company
  title: ''
  type: Blog
  url: https://prepublish.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://prepublish.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prepublish.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prepublish.ai/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://prepublish.ai/upload
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://prepublish.ai/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Prepublish AI provides a free, AI‑powered YouTube script checker for faceless, documentary, true‑crime and video‑essay creators. Users paste their script to receive hook, structure, pacing scores, rewrite suggestions, and a policy pre‑flight against YouTube guidelines, all without login or payment.
image: https://prepublish.ai/opengraph-image?3162d8d43a88ef57
layout: provider
mcp_servers:
- description: Remote MCP server at prepublish.ai.
  name: Prepublish AI MCP Server
  slug: prepublish-ai-mcp-yml
modified: '2026-11-21'
name: Prepublish AI
nav: Providers
network: true
overview: 'Prepublish AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, YouTube, Script Analysis, and Content Creation.


  The Prepublish AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Prepublish AI''s developer surface includes documentation, engineering blog, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: Prepublish AI Plans Pricing
  plan_count: 3
  slug: prepublish-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Prepublish AI API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: prepublish-ai-rules
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 28.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 11.9
    developer_ergonomics: 23.3
    discoverability: 60.0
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
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prepublish AI Domain Security
  slug: prepublish-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prepublish-ai
tags:
- Artificial Intelligence
- YouTube
- Script Analysis
- Content Creation
website: https://prepublish.ai/
---
