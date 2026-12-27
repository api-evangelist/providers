---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 20.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: ToolVet Agentic Access
  operation_count: 17
  slug: toolvet-app-agentic-access
  summary_line: 17 operations · 3 acting
api_count: 1
apis:
- description: The vetted directory of paid APIs and MCP servers for AI agents.
  name: ToolVet API
  slug: toolvet-api
- baseURL: https://toolvet.app
  baseurl_source: declared
  description: The Agents (paid) API from ToolVet — 4 operation(s) for agents (paid).
  name: ToolVet Agents (paid) API
  slug: toolvet-app-agents-paid-api
- baseURL: https://toolvet.app
  baseurl_source: declared
  description: The Free API from ToolVet — 10 operation(s) for free.
  name: ToolVet Free API
  slug: toolvet-app-free-api
- baseURL: https://toolvet.app
  baseurl_source: declared
  description: The Vendors (paid) API from ToolVet — 2 operation(s) for vendors (paid).
  name: ToolVet Vendors (paid) API
  slug: toolvet-app-vendors-paid-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/toolvet-app/capabilities/toolvet-app-capability-edges.yml
  title: ToolVet Business Capability Map
  type: CapabilityMap
  url: capabilities/toolvet-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toolvet-app/agentic-access/toolvet-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toolvet-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/toolvet-app/rules/toolvet-app-rules.yml
  title: ''
  type: Spectral
  url: rules/toolvet-app-rules.yml
- group: design
  href: https://artifacts.apis.io/toolvet-app/vocabulary/toolvet-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toolvet-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/toolvet-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/toolvet-app/changelog/toolvet-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/toolvet-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/toolvet-app/errors/toolvet-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toolvet-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toolvet-app/conformance/toolvet-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toolvet-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toolvet-app/llms/toolvet-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toolvet-app-llms.txt
- group: other
  href: https://artifacts.apis.io/toolvet-app/hosts/toolvet-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toolvet-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/toolvet-app/vendors/toolvet-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toolvet-app-vendors.yml
- group: build
  title: ''
  type: SDKs
  url: https://toolvet.app/s/sdk
- group: operate
  title: ''
  type: ChangeLog
  url: https://toolvet.app/changelog
- group: auth
  href: https://artifacts.apis.io/toolvet-app/security/toolvet-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toolvet-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://toolvet.app/
- group: docs
  title: ''
  type: Documentation
  url: https://toolvet.app/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://toolvet.app/openapi.json
- group: company
  title: ''
  type: Blog
  url: https://toolvet.app/blog
- group: company
  title: ''
  type: About
  url: https://toolvet.app/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toolvet.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toolvet.app/legal
created: '2026-11-26'
description: ToolVet is a platform that scores and monitors paid APIs and MCP servers, providing tools for agents, API owners, and builders. It runs scheduled checks, publishes performance and compliance data, and offers a marketplace for API services. The site includes documentation, blogs, pricing, and open data endpoints, helping users discover, evaluate, and integrate APIs securely and efficiently.
layout: provider
modified: '2026-11-26'
name: ToolVet
nav: Providers
network: true
overview: 'ToolVet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agents (paid) API, Free API, Vendors (paid) API, and 1 more. Tagged areas include API Directory, API scoring, x402 Payments, Weather APIs, and Search APIs.


  The ToolVet catalog on APIs.io includes 1 Spectral governance ruleset.


  ToolVet''s developer surface includes changelog, documentation, API reference, engineering blog, and 17 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ToolVet API Rules
  rule_count: 40
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 1
  slug: toolvet-app-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 19.5
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.65
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 52.0
    developer_ergonomics: 27.3
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: ToolVet Domain Security
  slug: toolvet-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: toolvet-app-submit-service
  slug: toolvet-app-submit-service
  url: https://artifacts.apis.io/toolvet-app/skills/toolvet-app-submit-service.md
slug: toolvet-app
tags:
- API Directory
- API scoring
- x402 Payments
- Weather APIs
- Search APIs
- Onchain crypto
- Developer Tools
website: https://toolvet.app/
---
