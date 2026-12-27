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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides AI visibility services as described on the pricing page.
  name: Ignored by AI API
  slug: ignored-by-ai-api
- baseURL: https://ignoredby.ai
  baseurl_source: declared
  description: Ignored by AI (Felicior) API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Ignored by AI (Felicior) API
  slug: ignoredby-ai-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/ignoredby-ai/plans/ignoredby-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ignoredby-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ignoredby-ai/rules/ignoredby-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/ignoredby-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/ignoredby-ai/json-ld/ignoredby-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ignoredby-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/ignoredby-ai/vocabulary/ignoredby-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ignoredby-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ignoredby-ai/data-model/ignoredby-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ignoredby-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/ignoredby-ai/cli/ignoredby-ai-cli.yml
  title: ''
  type: CLI
  url: cli/ignoredby-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/ignoredby-ai/conformance/ignoredby-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ignoredby-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ignoredby-ai/llms/ignoredby-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ignoredby-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/ignoredby-ai/mcp/ignoredby-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ignoredby-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ignoredby-ai/well-known/ignoredby-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ignoredby-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/ignoredby-ai/hosts/ignoredby-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ignoredby-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/ignoredby-ai/vendors/ignoredby-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ignoredby-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ignoredby.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ignoredby.ai/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ignoredby.ai/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://ignoredby.ai/press/
- group: auth
  href: https://artifacts.apis.io/ignoredby-ai/security/ignoredby-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ignoredby-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ignoredby.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://ignoredby.ai/app/claude/
coverage:
  checked: '2026-12-20'
  detail: No machine‑readable API specification was found on the provider's documentation site.
  evidence:
  - status: 200
    url: https://ignoredby.ai/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Ignored by AI (Felicior) provides a free, read‑only MCP server that checks a public website’s rules for AI crawlers, explains which crawlers retrieve information for answers and helps identify sources for business details. The service operates in Haarlem, the Netherlands, and offers up to six free checks per day without requiring login or API keys.
image: https://ignoredby.ai/assets/og-en.png
json_schemas:
- name: GetNlPrijzenKopieerResponse
  property_count: 1
  slug: ignoredby-ai-get-nl-prijzen-kopieer-response
jsonld:
- class_count: 1
  name: Ignoredby Ai Context
  property_count: 1
  slug: ignoredby-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at ignoredby.ai.
  name: Ignored by AI (Felicior) MCP Server
  slug: ignoredby-ai-mcp-yml
modified: '2026-12-20'
name: Ignored by AI (Felicior)
nav: Providers
network: true
overview: 'Ignored by AI (Felicior) is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI visibility check, Implementation services, Custom AI app, and Local Business.


  The Ignored by AI (Felicior) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ignored by AI (Felicior)''s developer surface includes CLI, pricing, documentation, and 16 more developer resources.'
plans:
- name: Ignored by AI (Felicior) Plans Pricing
  plan_count: 5
  slug: ignoredby-ai-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Ignored by AI (Felicior) API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: ignoredby-ai-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 29.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 21.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ignored by AI (Felicior) Domain Security
  slug: ignoredby-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ignoredby-ai
tags:
- AI visibility check
- Implementation services
- Custom AI app
- Local Business
website: https://ignoredby.ai/
---
