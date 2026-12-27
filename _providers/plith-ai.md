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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 5
  name: Plith Agentic Access
  operation_count: 75
  slug: plith-ai-agentic-access
  summary_line: 75 operations · 46 acting · 5 human-in-the-loop
api_count: 2
apis:
- baseURL: https://plith.ai
  baseurl_source: declared
  description: API key management
  name: Plith Auth API
  slug: plith-ai-auth-api
- baseURL: https://plith.ai
  baseurl_source: declared
  description: Credit balance and Stripe checkout
  name: Plith Billing API
  slug: plith-ai-billing-api
- baseURL: https://plith.ai
  baseurl_source: declared
  description: Health, changelog, data management
  name: Plith Infrastructure API
  slug: plith-ai-infrastructure-api
- baseURL: https://plith.ai
  baseurl_source: declared
  description: Accounts, keys, workspaces, members, billing and webhooks
  name: Plith Platform API
  slug: plith-ai-platform-api
- baseURL: https://plith.ai
  baseurl_source: declared
  description: Plan, run, and revise quality-scored deliverables
  name: Plith Rigor API
  slug: plith-ai-rigor-api
artifact_total: 17
asyncapis:
- description: ''
  name: Plith Ai Webhooks
  slug: plith-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/plith-ai/capabilities/plith-ai-capability-edges.yml
  title: Plith Business Capability Map
  type: CapabilityMap
  url: capabilities/plith-ai-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://plith.ai/docs/security
- group: agent
  href: https://artifacts.apis.io/plith-ai/agentic-access/plith-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plith-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/plith-ai/plans/plith-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plith-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/rules/plith-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/plith-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/json-ld/plith-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plith-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/plith-ai/vocabulary/plith-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plith-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plith-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/asyncapi/plith-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plith-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/data-model/plith-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plith-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/errors/plith-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plith-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plith-ai/conformance/plith-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plith-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/plith-ai/llms/plith-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plith-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/plith-ai/mcp/plith-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plith-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/plith-ai/well-known/plith-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plith-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/plith-ai/well-known/plith-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plith-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/plith-ai/hosts/plith-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plith-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/plith-ai/vendors/plith-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plith-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plith.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://plith.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://plith.ai/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plith.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plith.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://plith.ai/login
- group: auth
  href: https://artifacts.apis.io/plith-ai/authentication/plith-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plith-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plith-ai/security/plith-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plith-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plith-ai/security/plith-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plith-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plith.ai/
created: '2026-11-21'
description: Plith provides AI‑powered competitive scans, code reviews, SWOT analyses and gap assessments through its Rigor platform. Users describe tasks and receive consulting‑grade deliverables built on proven frameworks, with transparent methodology, source citations and quality gates. The service offers free credits, tiered pricing, and integrates with developer tools such as GitHub, enabling AI‑assisted project planning and execution.
image: https://plith.ai/brand/og-rigor.png
json_schemas:
- name: WorkflowWarning
  property_count: 3
  slug: plith-ai-workflow-warning
jsonld:
- class_count: 3
  name: Plith Ai Context
  property_count: 14
  slug: plith-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at plith.ai.
  name: Plith MCP Server
  slug: plith-ai-mcp-yml
modified: '2026-11-21'
name: Plith
nav: Providers
network: true
overview: 'Plith publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Auth API, Billing API, Infrastructure API, and 2 more. Tagged areas include Competitive Analysis, Code Review, AI workflow, Strategy consulting, and Developer Tools.


  The Plith catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Plith''s developer surface includes support, pricing, authentication, and 25 more developer resources.'
plans:
- name: Plith Plans Pricing
  plan_count: 4
  slug: plith-ai-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Plith API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 6
  slug: plith-ai-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.2
    catalog_earned_first_party: 12.0
    catalog_gap: 46.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 78.8
    developer_ergonomics: 18.0
    discoverability: 85.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plith Authentication
  slug: plith-ai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Plith Domain Security
  slug: plith-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Plith Vulnerability Disclosure
  slug: plith-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: plith-ai-billing-purchase
  slug: plith-ai-billing-purchase
  url: https://artifacts.apis.io/plith-ai/skills/plith-ai-billing-purchase.md
- name: plith-ai-create-and-verify-api-key
  slug: plith-ai-create-and-verify-api-key
  url: https://artifacts.apis.io/plith-ai/skills/plith-ai-create-and-verify-api-key.md
slug: plith-ai
tags:
- Competitive Analysis
- Code Review
- AI workflow
- Strategy consulting
- Developer Tools
website: https://plith.ai/
---
