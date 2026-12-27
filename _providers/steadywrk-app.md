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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 3
  name: STEADYWRK Agentic Access
  operation_count: 8
  slug: steadywrk-app-agentic-access
  summary_line: 8 operations · 5 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://steadywrk.app
  baseurl_source: declared
  description: Free readiness probe snapshots and ACP/UCP discovery file validation. Attested bilingual grades are the Store Guard SKU.
  name: STEADYWRK Agentic Commerce API
  slug: steadywrk-app-agentic-commerce-api
- baseURL: https://steadywrk.app
  baseurl_source: declared
  description: Public, no-auth reads. Safe to call with zero setup.
  name: STEADYWRK Dispatch Public API
  slug: steadywrk-app-dispatch-public-api
- baseURL: https://steadywrk.app
  baseurl_source: declared
  description: Key-gated dispatch writes (ApiKeyAuth via x-api-key).
  name: STEADYWRK Dispatch Write API
  slug: steadywrk-app-dispatch-write-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/steadywrk-app/agentic-access/steadywrk-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/steadywrk-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/steadywrk-app/plans/steadywrk-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/steadywrk-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/steadywrk-app/rules/steadywrk-app-rules.yml
  title: ''
  type: Spectral
  url: rules/steadywrk-app-rules.yml
- group: design
  href: https://artifacts.apis.io/steadywrk-app/json-ld/steadywrk-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/steadywrk-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/steadywrk-app/vocabulary/steadywrk-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steadywrk-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/steadywrk-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/steadywrk-app/data-model/steadywrk-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/steadywrk-app-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://steadywrk.app/security
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/authentication/steadywrk-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/steadywrk-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/steadywrk-app/errors/steadywrk-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/steadywrk-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/steadywrk-app/conformance/steadywrk-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/steadywrk-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/steadywrk-app/llms/steadywrk-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/steadywrk-app-llms.txt
- group: other
  href: https://artifacts.apis.io/steadywrk-app/a2a/steadywrk-app-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/steadywrk-app-a2a.yml
- group: build
  href: https://artifacts.apis.io/steadywrk-app/mcp/steadywrk-app-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/steadywrk-app-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/steadywrk-app/mcp/steadywrk-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/steadywrk-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-steadywrk-world-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-steadywrk-world-security.txt
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-steadywrk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-steadywrk-security.txt
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-steadywrk-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-steadywrk-org-security.txt
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-steadywrk-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-steadywrk-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-security.txt
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/steadywrk-app-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/steadywrk-app/well-known/steadywrk-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/steadywrk-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/steadywrk-app/hosts/steadywrk-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steadywrk-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/steadywrk-app/vendors/steadywrk-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/steadywrk-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://steadywrk.app/terms
- group: operate
  title: ''
  type: Support
  url: https://steadywrk.app/help
- group: operate
  title: ''
  type: StatusPage
  url: https://steadywrk.app/status
- group: auth
  title: ''
  type: Security
  url: https://steadywrk.app/security
- group: start
  title: ''
  type: Sandbox
  url: https://steadywrk.app/sandbox
- group: operate
  title: ''
  type: Roadmap
  url: https://steadywrk.app/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://steadywrk.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://steadywrk.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://steadywrk.app/press
- group: start
  title: ''
  type: Login
  url: https://steadywrk.app/sign-in
- group: other
  title: ''
  type: Leadership
  url: https://steadywrk.app/team/yousof
- group: docs
  title: ''
  type: Documentation
  url: https://steadywrk.app/agentic-commerce/guides
- group: company
  title: ''
  type: Blog
  url: https://steadywrk.app/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://steadywrk.app/developers/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://steadywrk.app/developers
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/security/steadywrk-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/steadywrk-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/security/steadywrk-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/steadywrk-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/steadywrk-app/security/steadywrk-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steadywrk-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://steadywrk.app/
created: '2026-11-25'
description: STEADYWRK is a superintelligence platform built and operated from Aqaba, Jordan. It offers practical tools for field work, storefront checks, integrations, and learning through its Academy. The company, owned by Crestflied Solutions, Inc., provides APIs for developers, covering dispatch, store‑guard, and other services, with documentation hosted on its own site.
image: https://steadywrk.app/api/og?title=STEADYWRK&subtitle=Work+you+can+stand+behind.&variant=brand
json_schemas:
- name: EstimateResponse
  property_count: 17
  slug: steadywrk-app-estimate-response
- name: IndexResponse
  property_count: 7
  slug: steadywrk-app-index-response
- name: OrderResponse
  property_count: 6
  slug: steadywrk-app-order-response
jsonld:
- class_count: 4
  name: Steadywrk App Context
  property_count: 35
  slug: steadywrk-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at steadywrk.app.
  name: STEADYWRK MCP Server
  slug: steadywrk-app-mcp-yml
modified: '2026-11-25'
name: STEADYWRK
nav: Providers
network: true
overview: 'STEADYWRK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agentic Commerce API, Dispatch Public API, and Dispatch Write API. Tagged areas include Company, Superintelligence, Field Work, and Learning.


  The STEADYWRK catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  STEADYWRK''s developer surface includes authentication, support, sandbox, pricing, documentation, engineering blog, getting-started guide, and 36 more developer resources.'
plans:
- name: STEADYWRK Plans Pricing
  plan_count: 3
  slug: steadywrk-app-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: STEADYWRK API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: steadywrk-app-rules
score:
  band: strong
  composite: 63.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 57.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.92
  coverage:
    artifact_dirs: 24
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 68.8
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: STEADYWRK Authentication
  slug: steadywrk-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: STEADYWRK Domain Security
  slug: steadywrk-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: STEADYWRK Vulnerability Disclosure
  slug: steadywrk-app-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: STEADYWRK Trust Center
  slug: steadywrk-app-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: dispatch-skill
  slug: steadywrk-app-dispatch-skill
  url: https://artifacts.apis.io/steadywrk-app/skills/steadywrk-app-dispatch-skill.md
slug: steadywrk-app
tags:
- Company
- Superintelligence
- Field Work
- Learning
website: https://steadywrk.app/
---
