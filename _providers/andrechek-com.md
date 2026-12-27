---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Room Planner Agentic Access
  operation_count: 3
  slug: andrechek-com-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: Free remote MCP server over Streamable HTTP with no authentication, exposing create_plan, check_layout and read_plan tools plus an MCP Apps viewer, registered in the official MCP Registry as com.andre
  name: Room Planner MCP Server
  slug: room-planner-mcp
- baseURL: https://room-planner.andrechek.com
  baseurl_source: declared
  description: The Plan API from Room Planner, for plan.
  name: Room Planner Plan API
  slug: andrechek-com-plan-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/andrechek-com/agentic-access/andrechek-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/andrechek-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/andrechek-com/rate-limits/andrechek-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/andrechek-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/andrechek-com/plans/andrechek-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/andrechek-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/andrechek-com/rules/andrechek-com-rules.yml
  title: ''
  type: Spectral
  url: rules/andrechek-com-rules.yml
- group: design
  href: https://artifacts.apis.io/andrechek-com/json-ld/andrechek-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/andrechek-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/andrechek-com/vocabulary/andrechek-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/andrechek-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/andrechek-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/andrechek-com/data-model/andrechek-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/andrechek-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/andrechek-com/conventions/andrechek-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/andrechek-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://room-planner.andrechek.com/support/#report
- group: design
  href: https://artifacts.apis.io/andrechek-com/errors/andrechek-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/andrechek-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/andrechek-com/conformance/andrechek-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/andrechek-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/andrechek-com/llms/andrechek-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andrechek-com-llms.txt
- group: build
  href: https://artifacts.apis.io/andrechek-com/mcp/andrechek-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/andrechek-com-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/andrechek-com/well-known/andrechek-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/andrechek-com-security.txt
- group: auth
  href: https://artifacts.apis.io/andrechek-com/well-known/andrechek-com-andrechek-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/andrechek-com-andrechek-security.txt
- group: agent
  href: https://artifacts.apis.io/andrechek-com/well-known/andrechek-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andrechek-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/andrechek-com/hosts/andrechek-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/andrechek-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/andrechek-com/vendors/andrechek-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/andrechek-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://room-planner.andrechek.com/
- group: auth
  href: https://artifacts.apis.io/andrechek-com/security/andrechek-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/andrechek-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/andrechek-com/security/andrechek-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andrechek-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://room-planner.andrechek.com/help/
- group: start
  title: ''
  type: GettingStarted
  url: https://room-planner.andrechek.com/agents/
- group: operate
  title: ''
  type: Support
  url: https://room-planner.andrechek.com/support/
- group: operate
  title: ''
  type: FAQ
  url: https://room-planner.andrechek.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://room-planner.andrechek.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://room-planner.andrechek.com/privacy/
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/EricAndrechek/Room-Planner
- group: other
  title: ''
  type: APICatalog
  url: https://room-planner.andrechek.com/.well-known/api-catalog
- group: other
  title: ''
  type: Subprocessors
  url: https://room-planner.andrechek.com/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://room-planner.andrechek.com/privacy/
created: '2026-12-24'
description: Room Planner is a free, browser-based room layout and furniture planner built by Eric Andrechek and served from room-planner.andrechek.com. Users set room dimensions, add doors, windows and furniture, and share a floor plan as a link whose layout lives in the URL fragment; plans are stored on the user's device with no account. For AI assistants it publishes a free, unauthenticated remote MCP server and a matching REST API (OpenAPI 3.1) that check a layout for overlaps, blocked doors and clearances and return an editable plan link, plus llms.txt, an RFC 9727 API catalog, an MCP server card and an Agent Skill.
image: https://room-planner.andrechek.com/pwa-512x512.png
jsonld:
- class_count: 4
  name: Andrechek Com Context
  property_count: 22
  slug: andrechek-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at room-planner.andrechek.com; 3 tools listed.
  name: Room Planner MCP Server
  slug: room-planner
modified: '2026-12-24'
name: Room Planner
nav: Providers
network: true
overview: 'Room Planner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Plan API, and 1 more. Tagged areas include Company, Room Planning, Floor Plans, Interior Design, and MCP.


  The Room Planner catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Room Planner''s developer surface includes documentation, getting-started guide, support, FAQ, and 28 more developer resources.'
plans:
- name: Room Planner Plans Pricing
  plan_count: 1
  slug: andrechek-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 4
  name: Room Planner Rate Limits
  slug: andrechek-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Room Planner API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: andrechek-com-rules
score:
  band: developing
  composite: 47.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.34
  coverage:
    artifact_dirs: 22
    catalog_earned: 76.2
    catalog_earned_first_party: 20.0
    catalog_gap: 38.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.0
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Room Planner Domain Security
  slug: andrechek-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Room Planner Vulnerability Disclosure
  slug: andrechek-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: make-a-checked-room-plan
  slug: andrechek-com-make-a-checked-room-plan
  url: https://artifacts.apis.io/andrechek-com/skills/andrechek-com-make-a-checked-room-plan.md
slug: andrechek-com
tags:
- Company
- Room Planning
- Floor Plans
- Interior Design
- MCP
- AI Agents
- Furniture Layout
website: https://room-planner.andrechek.com/
---
