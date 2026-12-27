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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: GroundTruth Field Intelligence Agentic Access
  operation_count: 3
  slug: gtfi-ai-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: API for GroundTruth scanning and GruntPay bidding services.
  name: GroundTruth + GruntPay API
  slug: groundtruth-gruntpay-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/gtfi-ai/agentic-access/gtfi-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gtfi-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gtfi-ai/plans/gtfi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gtfi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gtfi-ai/rules/gtfi-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gtfi-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/gtfi-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/gtfi-ai/conformance/gtfi-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gtfi-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gtfi-ai/llms/gtfi-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gtfi-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/gtfi-ai/mcp/gtfi-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gtfi-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gtfi-ai/mcp/gtfi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gtfi-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/gtfi-ai/hosts/gtfi-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gtfi-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gtfi-ai/vendors/gtfi-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gtfi-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://gtfi.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gtfi.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gtfi.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://gtfi.ai/login
- group: auth
  href: https://artifacts.apis.io/gtfi-ai/security/gtfi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gtfi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gtfi.ai/
created: '2026-11-10'
description: GroundTruth Field Intelligence provides an AI second set of eyes for subsurface scanning, offering QA for GPR, utility locating, CCTV pipe inspection, and Florida SB 4‑D milestone inspections. Their platform flags dangerous calls before excavation, with certified technicians reviewing each report, and offers tiered pricing including a free tier.
image: https://gtfi.ai/og-image.png?v=1
layout: provider
mcp_servers:
- description: Remote MCP server at gtfi.ai.
  name: GroundTruth Field Intelligence MCP Server
  slug: gtfi-ai-mcp-yml
modified: '2026-11-10'
name: GroundTruth Field Intelligence
nav: Providers
network: true
overview: 'GroundTruth Field Intelligence is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Subsurface, Utility, Inspection, and GroundTruth.


  The GroundTruth Field Intelligence catalog on APIs.io includes 1 Spectral governance ruleset.


  GroundTruth Field Intelligence''s developer surface includes pricing and 15 more developer resources.'
plans:
- name: GroundTruth Field Intelligence Plans Pricing
  plan_count: 7
  slug: gtfi-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: GroundTruth Field Intelligence API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: gtfi-ai-rules
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.19
      facet: regulatory
      mean: 13.2
      score: 11.9
      weight: 0.15
    base: 21.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.7
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 1.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.7
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gtfi-ai/gtfi-ai-2026-12-08T213505.png
security:
- kind: domain-security
  name: GroundTruth Field Intelligence Domain Security
  slug: gtfi-ai-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: gtfi-ai-scan-estimate-pricing
  slug: gtfi-ai-scan-estimate-pricing
  url: https://artifacts.apis.io/gtfi-ai/skills/gtfi-ai-scan-estimate-pricing.md
slug: gtfi-ai
tags:
- Artificial Intelligence
- Subsurface
- Utility
- Inspection
- GroundTruth
- Company
website: https://gtfi.ai/
---
