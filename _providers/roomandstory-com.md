---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Room & Story Agentic Access
  operation_count: 3
  slug: roomandstory-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://roomandstory.com
  baseurl_source: declared
  description: The Agents API from Room & Story — 2 operation(s) for agents.
  name: Room & Story Agents API
  slug: roomandstory-com-agents-api
- baseURL: https://roomandstory.com
  baseurl_source: declared
  description: The Mcp API from Room & Story — 1 operation(s) for mcp.
  name: Room & Story MCP API
  slug: roomandstory-com-mcp-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/roomandstory-com/capabilities/roomandstory-com-capability-edges.yml
  title: Room & Story Business Capability Map
  type: CapabilityMap
  url: capabilities/roomandstory-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/roomandstory-com/agentic-access/roomandstory-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roomandstory-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roomandstory-com/plans/roomandstory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roomandstory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roomandstory-com/rules/roomandstory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/roomandstory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/roomandstory-com/errors/roomandstory-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/roomandstory-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/roomandstory-com/conformance/roomandstory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roomandstory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roomandstory-com/llms/roomandstory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roomandstory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/roomandstory-com/mcp/roomandstory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/roomandstory-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/roomandstory-com/hosts/roomandstory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roomandstory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomandstory-com/vendors/roomandstory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roomandstory-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/roomandstory-com/authentication/roomandstory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/roomandstory-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/roomandstory-com/security/roomandstory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomandstory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomandstory.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://roomandstory.com/developers-builders
- group: start
  title: ''
  type: GettingStarted
  url: https://roomandstory.com/studio?task=staging
- group: operate
  title: ''
  type: Support
  url: https://roomandstory.com/contact
- group: company
  title: ''
  type: Blog
  url: https://roomandstory.com/journal
- group: commercial
  title: ''
  type: Pricing
  url: https://roomandstory.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomandstory.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomandstory.com/privacy
created: '2026-11-23'
description: Room & Story provides AI‑powered virtual staging and interior design services for real‑estate professionals. Their platform lets agents and developers transform empty property photos into furnished, stylized visuals and videos, accelerating listings and marketing. The service includes a studio for staging, development, and custom builds, plus a journal and pricing information for users.
image: https://roomandstory.com/optimized/6c8925160221-1600.webp
layout: provider
mcp_servers:
- description: Remote MCP server at roomandstory.com requiring an API key.
  name: Room & Story MCP Server
  slug: roomandstory-com-mcp-yml
modified: '2026-11-23'
name: Room & Story
nav: Providers
network: true
overview: 'Room & Story publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Agents API and MCP API. Tagged areas include Artificial Intelligence, Virtual Staging, Real Estate, Interior Design, and Software-as-a-Service.


  The Room & Story catalog on APIs.io includes 1 Spectral governance ruleset.


  Room & Story''s developer surface includes authentication, getting-started guide, support, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Room & Story Plans Pricing
  plan_count: 5
  slug: roomandstory-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Room & Story API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: roomandstory-com-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.27
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Room & Story Authentication
  slug: roomandstory-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Room & Story Domain Security
  slug: roomandstory-com-domain-security
  summary_line: TLSv1.3
slug: roomandstory-com
tags:
- Artificial Intelligence
- Virtual Staging
- Real Estate
- Interior Design
- Software-as-a-Service
website: https://roomandstory.com/
---
