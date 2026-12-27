---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: viridisconservation-com Agentic Access
  operation_count: 17
  slug: viridisconservation-com-agentic-access
  summary_line: 17 operations · 16 acting
api_count: 1
apis:
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The adoption API from viridisconservation-com — 2 operation(s) for adoption.
  name: viridisconservation-com Adoption API
  phrasing_intents:
  - id: plan_viridis_adoption
    intent: Select a Viridis tool and get its contract
    question: How do I choose a Viridis tool and get its exact quote and contract?
  - id: submit_paid_result_feedback
    intent: Record feedback on a paid result
    question: How do I give feedback on a delivered Viridis result?
  phrasing_ops: 2
  slug: viridisconservation-com-adoption-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The agents API from viridisconservation-com — 1 operation(s) for agents.
  name: viridisconservation-com Agents API
  phrasing_intents:
  - id: x402_hive_solve
    intent: Solve a problem with three agents under a budget
    question: How do I get three independent agents to solve a problem for me under a fixed budget?
  phrasing_ops: 1
  slug: viridisconservation-com-agents-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The climate API from viridisconservation-com — 1 operation(s) for climate.
  name: viridisconservation-com Climate API
  phrasing_intents:
  - id: x402_regulatory_radar_scan_regulations
    intent: Scan regulations for compliance
    question: Which energy and climate regulations apply to my company in California?
  phrasing_ops: 1
  slug: viridisconservation-com-climate-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The climate-compliance API from viridisconservation-com — 1 operation(s) for climate-compliance.
  name: viridisconservation-com Climate Compliance API
  phrasing_intents:
  - id: x402_regulatory_radar_monitor_changes
    intent: Monitor regulatory changes and deadlines
    question: What new regulations became effective in a jurisdiction this week?
  phrasing_ops: 1
  slug: viridisconservation-com-climate-compliance-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The conservation API from viridisconservation-com — 1 operation(s) for conservation.
  name: viridisconservation-com Conservation API
  phrasing_intents:
  - id: x402_os_decisions_build_decision_report
    intent: Orchestrate scenarios over Conservation OS previews
    question: Can I run several conservation scenarios over free OS previews for $1?
  phrasing_ops: 1
  slug: viridisconservation-com-conservation-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The construction API from viridisconservation-com — 1 operation(s) for construction.
  name: viridisconservation-com Construction API
  phrasing_intents:
  - id: x402_quantity_takeoff_calculate_takeoff
    intent: Calculate embodied carbon from materials or geometry
    question: How do I get material quantities for embodied carbon accounting?
  phrasing_ops: 1
  slug: viridisconservation-com-construction-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The csrd API from viridisconservation-com — 1 operation(s) for csrd.
  name: viridisconservation-com Csrd API
  phrasing_intents:
  - id: x402_disclosure_compiler_compile_disclosure
    intent: Compile a CSRD sustainability disclosure
    question: How do I generate a CSRD or IFRS S2 sustainability disclosure from company facts?
  phrasing_ops: 1
  slug: viridisconservation-com-csrd-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The ghg API from viridisconservation-com — 1 operation(s) for ghg.
  name: viridisconservation-com Ghg API
  phrasing_intents:
  - id: x402_ghg_ledger_calculate_inventory
    intent: Calculate a Scope 1, 2 and 3 GHG inventory
    question: How do I get an auditable greenhouse gas inventory from my activity records?
  phrasing_ops: 1
  slug: viridisconservation-com-ghg-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The routing API from viridisconservation-com — 1 operation(s) for routing.
  name: viridisconservation-com Routing API
  phrasing_intents:
  - id: x402_wu_wei_router_plan_workload
    intent: Route workloads across profiles
    question: How do I route a batch of tasks across up to 20 profiles?
  phrasing_ops: 1
  slug: viridisconservation-com-routing-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The security API from viridisconservation-com — 4 operation(s) for security.
  name: viridisconservation-com Security API
  phrasing_intents:
  - id: x402_security_preflight_security_preflight
    intent: Preflight an MCP agent for security
    question: Does my MCP agent manifest pass the security preflight?
  - id: x402_security_preflight_scan_source
    intent: Scan an MCP agent's source for vulns
    question: Can I scan my MCP agent's source code for known vulnerabilities?
  - id: x402_security_preflight_screen_injection
    intent: Screen MCP agent text samples for injection
    question: Can I screen my MCP agent's text samples for injection indicators?
  - id: x402_maxwell_defense_rehearse_defense
    intent: Rehearse a proof-of-work policy
    question: Can I rehearse a proof-of-work policy before activating it?
  phrasing_ops: 4
  slug: viridisconservation-com-security-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The Security Preflight API from viridisconservation-com — 2 operation(s) for security preflight.
  name: viridisconservation-com Security Preflight API
  phrasing_intents:
  - id: plan_security_preflight_recheck
    intent: Compare supplied artifacts against a prior assessment
    question: How do I check whether my current artifacts match a signed assessment?
  - id: get_public_security_preflight_receipt
    intent: Read a signed security assessment
    question: How do I read an existing signed assessment?
  phrasing_ops: 2
  slug: viridisconservation-com-security-preflight-api
- baseURL: https://mcp.viridisconservation.com
  baseurl_source: declared
  description: The tax-credit API from viridisconservation-com — 1 operation(s) for tax-credit.
  name: viridisconservation-com Tax Credit API
  phrasing_intents:
  - id: x402_taxcredit_engine_calculate_tax_credit
    intent: Calculate a clean-energy tax credit
    question: How much tax credit does a clean-energy project qualify for?
  phrasing_ops: 1
  slug: viridisconservation-com-tax-credit-api
artifact_total: 33
common:
- group: other
  href: https://artifacts.apis.io/viridisconservation-com/capabilities/viridisconservation-com-capability-edges.yml
  title: viridisconservation-com Business Capability Map
  type: CapabilityMap
  url: capabilities/viridisconservation-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/viridisconservation-com/agentic-access/viridisconservation-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/viridisconservation-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/viridisconservation-com/plans/viridisconservation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viridisconservation-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/rules/viridisconservation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/viridisconservation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/vocabulary/viridisconservation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viridisconservation-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/viridisconservation-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/conventions/viridisconservation-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/viridisconservation-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/conventions/viridisconservation-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/viridisconservation-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://viridisconservation.com/security
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/errors/viridisconservation-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/viridisconservation-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/viridisconservation-com/conformance/viridisconservation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viridisconservation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viridisconservation-com/llms/viridisconservation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viridisconservation-com-llms.txt
- group: other
  href: https://artifacts.apis.io/viridisconservation-com/a2a/viridisconservation-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/viridisconservation-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/viridisconservation-com/mcp/viridisconservation-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/viridisconservation-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/viridisconservation-com/mcp/viridisconservation-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/viridisconservation-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/viridisconservation-com/hosts/viridisconservation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viridisconservation-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://viridisconservation.com/security
- group: auth
  href: https://artifacts.apis.io/viridisconservation-com/authentication/viridisconservation-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/viridisconservation-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/viridisconservation-com/security/viridisconservation-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/viridisconservation-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/viridisconservation-com/security/viridisconservation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viridisconservation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viridisconservation.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://viridisconservation.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://viridisconservation.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://viridisconservation.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://viridisconservation.com/project-pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viridisconservation.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viridisconservation.com/privacy
- group: start
  title: ''
  type: Login
  url: https://viridisconservation.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viridisconservation
- group: commercial
  href: https://artifacts.apis.io/viridisconservation-com/terms/viridisconservation-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/viridisconservation-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/viridisconservation-com/privacy/viridisconservation-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viridisconservation-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/viridisconservation-com/eligibility/viridisconservation-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/viridisconservation-com-eligibility.yml
created: '2026-10-29'
description: Viridis Ecological OS provides an ecological operating system for business, industry and conservation, enabling users to frame decisions, compare supported options and costs, review evidence, and track follow-up. It supports ecological and economic decision-making through a comprehensive platform.
finops:
- has_sources: true
  method: derived
  name: viridisconservation-com Finops
  primary_unit: ''
  service_category: ''
  slug: viridisconservation-com-finops
  template: true
image: https://viridisconservation.com/brand/viridis-mark.svg
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.viridisconservation.com.
  name: viridisconservation-com MCP Server
  slug: viridisconservation-com-mcp-yml
modified: '2026-10-29'
name: viridisconservation-com
nav: Providers
network: true
overview: 'viridisconservation-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Adoption API, Agents API, Climate API, and 9 more. Tagged areas include Conservation, Environment, Data, and Software-as-a-Service.


  The viridisconservation-com catalog on APIs.io includes 1 Spectral governance ruleset.


  viridisconservation-com''s developer surface includes authentication, documentation, API reference, pricing, and 28 more developer resources.'
plans:
- name: viridisconservation-com Plans Pricing
  plan_count: 4
  slug: viridisconservation-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: viridisconservation-com API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: viridisconservation-com-rules
score:
  band: developing
  composite: 52.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.65
  coverage:
    artifact_dirs: 34
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 22.0
    contract_quality: 57.6
    developer_ergonomics: 43.5
    discoverability: 66.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/viridisconservation-com/viridisconservation-com-2026-11-03T145833.png
security:
- kind: authentication
  name: viridisconservation-com Authentication
  slug: viridisconservation-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: viridisconservation-com Domain Security
  slug: viridisconservation-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: viridisconservation-com Trust Center
  slug: viridisconservation-com-trust-center
  summary_line: trust center published
skill_count: 13
skills:
- name: disclosure-compiler-compile-disclosure
  slug: viridisconservation-com-disclosure-compiler-compile_disclosure
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-disclosure-compiler-compile_disclosure.md
- name: ghg-ledger-calculate-inventory
  slug: viridisconservation-com-ghg-ledger-calculate_inventory
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-ghg-ledger-calculate_inventory.md
- name: hive-solve
  slug: viridisconservation-com-hive-solve
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-hive-solve.md
- name: maxwell-defense-rehearse-defense
  slug: viridisconservation-com-maxwell-defense-rehearse_defense
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-maxwell-defense-rehearse_defense.md
- name: os-decisions-build-decision-report
  slug: viridisconservation-com-os-decisions-build_decision_report
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-os-decisions-build_decision_report.md
- name: quantity-takeoff-calculate-takeoff
  slug: viridisconservation-com-quantity-takeoff-calculate_takeoff
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-quantity-takeoff-calculate_takeoff.md
- name: regulatory-radar-monitor-changes
  slug: viridisconservation-com-regulatory-radar-monitor_changes
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-regulatory-radar-monitor_changes.md
- name: regulatory-radar-scan-regulations
  slug: viridisconservation-com-regulatory-radar-scan_regulations
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-regulatory-radar-scan_regulations.md
- name: security-preflight-scan-source
  slug: viridisconservation-com-security-preflight-scan_source
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-security-preflight-scan_source.md
- name: security-preflight-screen-injection
  slug: viridisconservation-com-security-preflight-screen_injection
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-security-preflight-screen_injection.md
- name: security-preflight-security-preflight
  slug: viridisconservation-com-security-preflight-security_preflight
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-security-preflight-security_preflight.md
- name: taxcredit-engine-calculate-tax-credit
  slug: viridisconservation-com-taxcredit-engine-calculate_tax_credit
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-taxcredit-engine-calculate_tax_credit.md
- name: wu-wei-router-plan-workload
  slug: viridisconservation-com-wu-wei-router-plan_workload
  url: https://artifacts.apis.io/viridisconservation-com/skills/viridisconservation-com-wu-wei-router-plan_workload.md
slug: viridisconservation-com
tags:
- Conservation
- Environment
- Data
- Software-as-a-Service
website: https://viridisconservation.com/
---
