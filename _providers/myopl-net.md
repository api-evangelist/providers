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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: myopl-net Agentic Access
  operation_count: 3
  slug: myopl-net-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.myopl.net
  baseurl_source: declared
  conformant_ops: 1
  description: The Mcp API from myopl-net — 3 operation(s) for mcp.
  name: myopl-net MCP API
  phrasing_intents:
  - id: callMyoplPublicMcp
    intent: Call public MYOPL tools over MCP
    question: How do I look up a player's rating using the public MCP endpoint?
  - id: getMyoplPublicMcpServerCard
    intent: Discover the public MCP endpoint URL
    question: Where do I find the remote URL for public MCP calls?
  - id: callMyoplPersonalMcp
    intent: Call personal MYOPL tools for the signed-in account
    question: How do I call MYOPL tools for my own account?
  phrasing_ops: 3
  slug: myopl-net-mcp-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/myopl-net/capabilities/myopl-net-capability-edges.yml
  title: myopl-net Business Capability Map
  type: CapabilityMap
  url: capabilities/myopl-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/myopl-net/agentic-access/myopl-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myopl-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myopl-net/plans/myopl-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myopl-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myopl-net/rules/myopl-net-rules.yml
  title: ''
  type: Spectral
  url: rules/myopl-net-rules.yml
- group: design
  href: https://artifacts.apis.io/myopl-net/json-ld/myopl-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myopl-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/myopl-net/vocabulary/myopl-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myopl-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myopl-net/data-model/myopl-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myopl-net-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://myopl.net/security-policy/
- group: auth
  href: https://artifacts.apis.io/myopl-net/authentication/myopl-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myopl-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/myopl-net/errors/myopl-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myopl-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myopl-net/conformance/myopl-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myopl-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myopl-net/llms/myopl-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myopl-net-llms.txt
- group: other
  href: https://artifacts.apis.io/myopl-net/a2a/myopl-net-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/myopl-net-a2a.yml
- group: agent
  href: https://artifacts.apis.io/myopl-net/mcp/myopl-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/myopl-net-mcp.yml
- group: auth
  href: https://artifacts.apis.io/myopl-net/well-known/myopl-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myopl-net-security.txt
- group: auth
  href: https://artifacts.apis.io/myopl-net/well-known/myopl-net-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myopl-net-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/myopl-net/well-known/myopl-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myopl-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/myopl-net/hosts/myopl-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myopl-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/myopl-net/vendors/myopl-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myopl-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myopl.net/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://myopl.net/wiki/clubs/registering-a-new-club/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myopl.net/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://myopl.net/wiki/get-started/
- group: docs
  href: https://myopl.net/developers/
  title: ''
  type: APIReference
  url: https://myopl.net/developers/?utm_source=home&utm_medium=web
- group: auth
  href: https://artifacts.apis.io/myopl-net/scopes/myopl-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/myopl-net-scopes.yml
- group: auth
  href: https://artifacts.apis.io/myopl-net/security/myopl-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myopl-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myopl-net/security/myopl-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myopl-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myopl.net/
- group: docs
  title: ''
  type: Documentation
  url: https://myopl.net/openapi.json
- group: commercial
  href: https://artifacts.apis.io/myopl-net/terms/myopl-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myopl-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/myopl-net/privacy/myopl-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/myopl-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/myopl-net/eligibility/myopl-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/myopl-net-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/myopl-net/ai-preferences/myopl-net-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/myopl-net-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://myopl.net/.well-known/agent-skills/index.json
created: '2026-10-30'
description: MYOPL is a platform that helps recreational pickleball players find local games, track match statistics, and build personal ratings. It offers tools for organizing rotating doubles matches, connecting community members, and enhancing the open‑play experience with real‑time scoring and social features. The service targets casual athletes seeking convenient ways to join games, improve skills, and engage with a vibrant pickleball community across multiple regions.
finops:
- has_sources: true
  method: derived
  name: myopl-net Finops
  primary_unit: seat
  service_category: ''
  slug: myopl-net-finops
  template: false
image: https://myopl.net/assets/MYOPL_App_Icon_512.png?v=20260824-1
json_schemas:
- name: McpRequest
  property_count: 0
  slug: myopl-net-mcp-request
- name: McpResponse
  property_count: 0
  slug: myopl-net-mcp-response
jsonld:
- class_count: 37
  name: Myopl Net Context
  property_count: 62
  slug: myopl-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at myopl.net.
  name: myopl-net MCP Server
  slug: myopl-net-mcp-yml
modified: '2026-10-30'
name: myopl-net
nav: Providers
network: true
overview: 'myopl-net publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: MCP API. Tagged areas include Company, Pickleball, Sports, Community, and Platform.


  The myopl-net catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  myopl-net''s developer surface includes authentication, signup flow, getting-started guide, API reference, documentation, and 29 more developer resources.'
plans:
- name: myopl-net Plans Pricing
  plan_count: 3
  slug: myopl-net-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: myopl-net API Rules
  rule_count: 70
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 7
  slug: myopl-net-rules
scopes:
- name: myopl-net Scopes
  scope_count: 4
  slug: myopl-net-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.31
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 75.7
    developer_ergonomics: 45.8
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/myopl-net/myopl-net-2026-11-03T135938.png
security:
- kind: authentication
  name: myopl-net Authentication
  slug: myopl-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: myopl-net Domain Security
  slug: myopl-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: myopl-net Vulnerability Disclosure
  slug: myopl-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: myopl-net
tags:
- Company
- Pickleball
- Sports
- Community
- Platform
website: https://myopl.net/
---
