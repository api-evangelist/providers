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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Pixeloa Agentic Access
  operation_count: 3
  slug: pixeloa-ai-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pixeloa.ai
  baseurl_source: declared
  description: The items API from Pixeloa — 1 operation(s) for items.
  name: Pixeloa Items API
  slug: pixeloa-ai-items-api
- baseURL: https://pixeloa.ai
  baseurl_source: declared
  description: The me API from Pixeloa — 1 operation(s) for me.
  name: Pixeloa Me API
  slug: pixeloa-ai-me-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/pixeloa-ai/capabilities/pixeloa-ai-capability-edges.yml
  title: Pixeloa Business Capability Map
  type: CapabilityMap
  url: capabilities/pixeloa-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pixeloa-ai/agentic-access/pixeloa-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixeloa-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pixeloa-ai/plans/pixeloa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixeloa-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/rules/pixeloa-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/pixeloa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/json-ld/pixeloa-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixeloa-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/vocabulary/pixeloa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixeloa-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pixeloa-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/data-model/pixeloa-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixeloa-ai-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://pixeloa.ai/docs/agents#rules
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/errors/pixeloa-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixeloa-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pixeloa-ai/conformance/pixeloa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixeloa-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixeloa-ai/llms/pixeloa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixeloa-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixeloa-ai/mcp/pixeloa-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pixeloa-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/pixeloa-ai/well-known/pixeloa-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pixeloa-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/pixeloa-ai/well-known/pixeloa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixeloa-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixeloa-ai/hosts/pixeloa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixeloa-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pixeloa-ai/vendors/pixeloa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixeloa-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pixeloa.ai/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixeloa.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixeloa.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pixeloa.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://pixeloa.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pixeloa.ai/docs/agents
- group: auth
  href: https://artifacts.apis.io/pixeloa-ai/authentication/pixeloa-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixeloa-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixeloa-ai/security/pixeloa-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pixeloa-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pixeloa-ai/security/pixeloa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixeloa-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixeloa.ai/
created: '2026-11-21'
description: Pixeloa exists because size is the one thing a photo cannot show, and the thing people hesitate over most before they buy. It provides true-to-scale 3D and AR previews from product photos, helping small businesses showcase their products accurately. Founded by a maritime officer turned AI entrepreneur, Pixeloa aims to solve visual uncertainty in e‑commerce.
image: https://pixeloa.ai/og/default.jpg
json_schemas:
- name: Item
  property_count: 12
  slug: pixeloa-ai-item
jsonld:
- class_count: 2
  name: Pixeloa Ai Context
  property_count: 13
  slug: pixeloa-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at pixeloa.ai requiring an API key.
  name: Pixeloa MCP Server
  slug: pixeloa-ai-mcp-yml
modified: '2026-11-21'
name: Pixeloa
nav: Providers
network: true
overview: 'Pixeloa publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Items API and Me API. Tagged areas include Company, Artificial Intelligence, Augmented Reality, E-Commerce, and 3D.


  The Pixeloa catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixeloa''s developer surface includes pricing, engineering blog, API reference, authentication, and 23 more developer resources.'
plans:
- name: Pixeloa Plans Pricing
  plan_count: 4
  slug: pixeloa-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Pixeloa API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pixeloa-ai-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.36
  coverage:
    artifact_dirs: 23
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 63.3
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pixeloa Authentication
  slug: pixeloa-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pixeloa Domain Security
  slug: pixeloa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pixeloa Vulnerability Disclosure
  slug: pixeloa-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: pixeloa-ai-manage-items
  slug: pixeloa-ai-manage-items
  url: https://artifacts.apis.io/pixeloa-ai/skills/pixeloa-ai-manage-items.md
slug: pixeloa-ai
tags:
- Company
- Artificial Intelligence
- Augmented Reality
- E-Commerce
- 3D
website: https://pixeloa.ai/
---
