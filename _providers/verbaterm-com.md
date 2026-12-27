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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Verbaterm Agentic Access
  operation_count: 11
  slug: verbaterm-com-agentic-access
  summary_line: 11 operations · 3 acting
api_count: 1
apis:
- baseURL: https://verbaterm.com
  baseurl_source: declared
  description: API entitlement and current-month credit usage.
  name: Verbaterm Account API
  slug: verbaterm-com-account-api
- baseURL: https://verbaterm.com
  baseurl_source: declared
  description: Private review and Ask/Q&A — require API key; debit plan allowance.
  name: Verbaterm AI actions API
  slug: verbaterm-com-ai-actions-api
- baseURL: https://verbaterm.com
  baseurl_source: declared
  description: Machine-readable discovery and agent onboarding.
  name: Verbaterm Discovery API
  slug: verbaterm-com-discovery-api
- baseURL: https://verbaterm.com
  baseurl_source: declared
  description: Keyless (~150/day/IP, 1–2 QPS) or API-credit authenticated corpus reads.
  name: Verbaterm Public library API
  slug: verbaterm-com-public-library-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/verbaterm-com/capabilities/verbaterm-com-capability-edges.yml
  title: Verbaterm Business Capability Map
  type: CapabilityMap
  url: capabilities/verbaterm-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verbaterm-com/agentic-access/verbaterm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verbaterm-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/verbaterm-com/plans/verbaterm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/verbaterm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/verbaterm-com/rules/verbaterm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verbaterm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/verbaterm-com/json-ld/verbaterm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verbaterm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/verbaterm-com/vocabulary/verbaterm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verbaterm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verbaterm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verbaterm-com/data-model/verbaterm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verbaterm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/verbaterm-com/errors/verbaterm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verbaterm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verbaterm-com/conformance/verbaterm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verbaterm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verbaterm-com/llms/verbaterm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verbaterm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/verbaterm-com/mcp/verbaterm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/verbaterm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/verbaterm-com/well-known/verbaterm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verbaterm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verbaterm-com/hosts/verbaterm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verbaterm-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://verbaterm.com/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://verbaterm.com/developers?credits=5000
- group: auth
  href: https://artifacts.apis.io/verbaterm-com/authentication/verbaterm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verbaterm-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verbaterm-com/security/verbaterm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verbaterm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verbaterm.com/
- group: docs
  title: ''
  type: Documentation
  url: https://verbaterm.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://verbaterm.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://verbaterm.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://verbaterm.com/plans
- group: company
  title: ''
  type: Blog
  url: https://verbaterm.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verbaterm.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verbaterm.com/terms
created: '2026-11-28'
description: Verbaterm provides plain‑English reviews of Terms of Service, privacy policies, and subscription agreements. By uploading or pasting policy text, users receive a concise risk summary with severity scores, citations to source excerpts, and themed sections such as data use, cancellation, and renewal clauses. The service operates in beta, offering free limited reviews and paid plans for higher volume, while ensuring that private submissions remain confidential and never published publicly.
image: https://verbaterm.com/og/verbaterm-og.png
json_schemas:
- name: ApiAccount
  property_count: 3
  slug: verbaterm-com-api-account
- name: AskRequest
  property_count: 3
  slug: verbaterm-com-ask-request
- name: LibraryListItem
  property_count: 6
  slug: verbaterm-com-library-list-item
- name: StartReviewRequest
  property_count: 3
  slug: verbaterm-com-start-review-request
- name: StartReviewResponse
  property_count: 3
  slug: verbaterm-com-start-review-response
jsonld:
- class_count: 6
  name: Verbaterm Com Context
  property_count: 20
  slug: verbaterm-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at verbaterm.com.
  name: Verbaterm MCP Server
  slug: verbaterm-com-mcp-yml
modified: '2026-11-28'
name: Verbaterm
nav: Providers
network: true
overview: 'Verbaterm publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, AI actions API, Discovery API, and 1 more. Tagged areas include Company, Policy Review, Legal Tech, Software-as-a-Service, and Artificial Intelligence.


  The Verbaterm catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verbaterm''s developer surface includes API reference, authentication, documentation, getting-started guide, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: Verbaterm Plans Pricing
  plan_count: 3
  slug: verbaterm-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Verbaterm API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: verbaterm-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.57
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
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
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verbaterm Authentication
  slug: verbaterm-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Verbaterm Domain Security
  slug: verbaterm-com-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: verbaterm-com-discover-resources
  slug: verbaterm-com-discover-resources
  url: https://artifacts.apis.io/verbaterm-com/skills/verbaterm-com-discover-resources.md
- name: verbaterm-com-start-private-review
  slug: verbaterm-com-start-private-review
  url: https://artifacts.apis.io/verbaterm-com/skills/verbaterm-com-start-private-review.md
slug: verbaterm-com
tags:
- Company
- Policy Review
- Legal Tech
- Software-as-a-Service
- Artificial Intelligence
website: https://verbaterm.com/
---
