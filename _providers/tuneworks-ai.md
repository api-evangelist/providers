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
    error_semantics: derived
    event_surface_described: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TuneWorks API provides tools for vehicle performance data and diagnostics. Documentation is at the API reference page.
  name: TuneWorks API
  slug: tuneworks-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/tuneworks-ai/plans/tuneworks-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuneworks-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/rules/tuneworks-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tuneworks-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/json-ld/tuneworks-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tuneworks-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/vocabulary/tuneworks-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tuneworks-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tuneworks-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/data-model/tuneworks-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuneworks-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/errors/tuneworks-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tuneworks-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tuneworks-ai/conformance/tuneworks-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuneworks-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tuneworks-ai/llms/tuneworks-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuneworks-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tuneworks-ai/mcp/tuneworks-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tuneworks-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tuneworks-ai/well-known/tuneworks-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tuneworks-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tuneworks-ai/hosts/tuneworks-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tuneworks-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tuneworks-ai/vendors/tuneworks-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tuneworks-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tuneworks.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tuneworks.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://tuneworks.ai/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://tuneworks.ai/articles/how-to-use-tire-temperatures-for-setup-changes
- group: auth
  href: https://artifacts.apis.io/tuneworks-ai/security/tuneworks-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuneworks-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tuneworks.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tuneworks.ai/tools
- group: docs
  title: ''
  type: Documentation
  url: https://tuneworks.ai/api/reference
- group: docs
  title: ''
  type: APIReference
  url: https://tuneworks.ai/api/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://tuneworks.ai/pricing
coverage:
  checked: '2026-11-27'
  detail: API reference page returns HTML with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://tuneworks.ai/api/reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: TuneWorks provides an AI‑powered platform for performance vehicle owners to manage modifications, setups, sessions, maintenance, and ECU logs. The service connects car data, offers smart troubleshooting, and helps users move their builds forward with automated insights and community sharing.
image: https://tuneworks.ai/tuneworks-mark.png
jsonld:
- class_count: 25
  name: Tuneworks Ai Context
  property_count: 282
  slug: tuneworks-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at tuneworks.ai.
  name: TuneWorks MCP Server
  slug: tuneworks-ai-mcp-yml
modified: '2026-11-27'
name: TuneWorks
nav: Providers
network: true
overview: 'TuneWorks publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Automotive, Performance, and Vehicles.


  The TuneWorks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TuneWorks'' developer surface includes getting-started guide, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: TuneWorks Plans Pricing
  plan_count: 2
  slug: tuneworks-ai-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: TuneWorks API Rules
  rule_count: 52
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 6
  slug: tuneworks-ai-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.8
    catalog_earned_first_party: 8.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 39.0
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.9
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TuneWorks Domain Security
  slug: tuneworks-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: tuneworks-ai-attachment-management
  slug: tuneworks-ai-attachment-management
  url: https://artifacts.apis.io/tuneworks-ai/skills/tuneworks-ai-attachment-management.md
- name: tuneworks-ai-create-and-invite-team
  slug: tuneworks-ai-create-and-invite-team
  url: https://artifacts.apis.io/tuneworks-ai/skills/tuneworks-ai-create-and-invite-team.md
- name: tuneworks-ai-create-and-list-shop-lists
  slug: tuneworks-ai-create-and-list-shop-lists
  url: https://artifacts.apis.io/tuneworks-ai/skills/tuneworks-ai-create-and-list-shop-lists.md
- name: tuneworks-ai-manage-user-preferences
  slug: tuneworks-ai-manage-user-preferences
  url: https://artifacts.apis.io/tuneworks-ai/skills/tuneworks-ai-manage-user-preferences.md
- name: tuneworks-ai-share-build
  slug: tuneworks-ai-share-build
  url: https://artifacts.apis.io/tuneworks-ai/skills/tuneworks-ai-share-build.md
slug: tuneworks-ai
tags:
- Company
- Artificial Intelligence
- Automotive
- Performance
- Vehicles
website: https://tuneworks.ai/
---
