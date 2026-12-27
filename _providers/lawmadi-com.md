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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Lawmadi Agentic Access
  operation_count: 12
  slug: lawmadi-com-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 1
apis:
- baseURL: https://lawmadi.com
  baseurl_source: declared
  description: The Agent discovery API from Lawmadi — 8 operation(s) for agent discovery.
  name: Lawmadi Agent discovery API
  slug: lawmadi-com-agent-discovery-api
- baseURL: https://lawmadi.com
  baseurl_source: declared
  description: The Ask API from Lawmadi — 1 operation(s) for ask.
  name: Lawmadi Ask API
  slug: lawmadi-com-ask-api
- baseURL: https://lawmadi.com
  baseurl_source: declared
  description: The Ask Stream API from Lawmadi — 1 operation(s) for ask stream.
  name: Lawmadi Ask Stream API
  slug: lawmadi-com-ask-stream-api
- baseURL: https://lawmadi.com
  baseurl_source: declared
  description: The Pricing API from Lawmadi — 2 operation(s) for pricing.
  name: Lawmadi Pricing API
  slug: lawmadi-com-pricing-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/lawmadi-com/capabilities/lawmadi-com-capability-edges.yml
  title: Lawmadi Business Capability Map
  type: CapabilityMap
  url: capabilities/lawmadi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lawmadi-com/agentic-access/lawmadi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lawmadi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lawmadi-com/plans/lawmadi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lawmadi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lawmadi-com/rules/lawmadi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lawmadi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lawmadi-com/vocabulary/lawmadi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lawmadi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lawmadi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lawmadi-com/errors/lawmadi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lawmadi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lawmadi-com/conformance/lawmadi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lawmadi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lawmadi-com/llms/lawmadi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lawmadi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/lawmadi-com/a2a/lawmadi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lawmadi-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lawmadi-com/mcp/lawmadi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lawmadi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lawmadi-com/well-known/lawmadi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lawmadi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lawmadi-com/hosts/lawmadi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawmadi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawmadi-com/vendors/lawmadi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawmadi-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://lawmadi.com/news
- group: auth
  href: https://artifacts.apis.io/lawmadi-com/scopes/lawmadi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lawmadi-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/lawmadi-com/authentication/lawmadi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lawmadi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lawmadi-com/security/lawmadi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawmadi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lawmadi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lawmadi.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://lawmadi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lawmadi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lawmadi.com/privacy
created: '2026-11-14'
description: Lawmadi provides a free AI-powered legal analysis platform covering over 60 fields such as unfair dismissal, divorce, and many other legal issues. The service leverages real national statutes from law.go.kr, offering AI-generated answers that are cross‑checked against official legislation. It includes features like real‑time law citation verification, AI‑driven case analysis, and upcoming lawyer‑search services. Lawmadi aims to give users clear, evidence‑based legal information, while clearly stating it does not replace professional legal counsel.
image: https://lawmadi.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at lawmadi.com.
  name: Lawmadi MCP Server
  slug: lawmadi-com-mcp-yml
modified: '2026-11-14'
name: Lawmadi
nav: Providers
network: true
overview: 'Lawmadi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent discovery API, Ask API, Ask Stream API, and 1 more. Tagged areas include Legal Tech, Artificial Intelligence, Korean, and Law.


  The Lawmadi catalog on APIs.io includes 1 Spectral governance ruleset.


  Lawmadi''s developer surface includes authentication, documentation, pricing, and 20 more developer resources.'
plans:
- name: Lawmadi Plans Pricing
  plan_count: 4
  slug: lawmadi-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Lawmadi API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: lawmadi-com-rules
scopes:
- name: Lawmadi Scopes
  scope_count: 2
  slug: lawmadi-com-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.0
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 54.7
    developer_ergonomics: 22.7
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lawmadi-com/lawmadi-com-2026-12-08T224035.png
security:
- kind: authentication
  name: Lawmadi Authentication
  slug: lawmadi-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lawmadi Domain Security
  slug: lawmadi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: lawmadi-com-ask-legal-question
  slug: lawmadi-com-ask-legal-question
  url: https://artifacts.apis.io/lawmadi-com/skills/lawmadi-com-ask-legal-question.md
slug: lawmadi-com
tags:
- Legal Tech
- Artificial Intelligence
- Korean
- Law
website: https://lawmadi.com/
---
