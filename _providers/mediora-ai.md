---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Mediora.AI Agentic Access
  operation_count: 6
  slug: mediora-ai-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: Anonymous read‑only JSON access to Mediora.AI catalogs of lab markers, medical conditions and symptoms.
  name: Mediora.AI Public Catalog API
  slug: medioraai-public-catalog-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/mediora-ai/agentic-access/mediora-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mediora-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mediora-ai/plans/mediora-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mediora-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mediora-ai/rules/mediora-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/mediora-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/mediora-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mediora-ai/errors/mediora-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mediora-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mediora-ai/conformance/mediora-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mediora-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mediora-ai/llms/mediora-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mediora-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/mediora-ai/mcp/mediora-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/mediora-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mediora-ai/mcp/mediora-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mediora-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mediora-ai/well-known/mediora-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mediora-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/mediora-ai/hosts/mediora-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mediora-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mediora-ai/vendors/mediora-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mediora-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mediora.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mediora.ai/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mediora.ai/en/pricing
- group: start
  title: ''
  type: Login
  url: https://www.mediora.ai/en/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.mediora.ai/en/guides/free-ai-lab-report-analyzer
- group: docs
  title: ''
  type: APIReference
  url: https://www.mediora.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/mediora-ai/security/mediora-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mediora-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mediora.ai/
created: '2026-11-18'
description: Mediora.AI provides AI-powered explanations of medical lab results in plain language across English, Russian, and Hebrew. Operated by SLAtech Ltd., the service offers free uploads, family account management, health scoring, and detailed marker interpretations without diagnosing. It targets patients, doctors, and medical students, emphasizing data privacy and user control.
image: https://www.mediora.ai/images/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mediora.ai.
  name: Mediora.AI MCP Server
  slug: mediora-ai-mcp-yml
modified: '2026-11-18'
name: Mediora.AI
nav: Providers
network: true
overview: 'Mediora.AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lab result interpretation, Medical AI, Doctor tool, and Telegram Bot.


  The Mediora.AI catalog on APIs.io includes 1 Spectral governance ruleset.


  Mediora.AI''s developer surface includes pricing, documentation, API reference, and 17 more developer resources.'
plans:
- name: Mediora.AI Plans Pricing
  plan_count: 1
  slug: mediora-ai-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Mediora.AI API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: mediora-ai-rules
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mediora-ai/mediora-ai-2026-12-08T230559.png
security:
- kind: domain-security
  name: Mediora.AI Domain Security
  slug: mediora-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mediora-ai
tags:
- Lab result interpretation
- Medical AI
- Doctor tool
- Telegram Bot
website: https://mediora.ai/
---
