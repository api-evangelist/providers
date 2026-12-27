---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: RRM Academy Agentic Access
  operation_count: 23
  slug: rrmacademy-org-agentic-access
  summary_line: 23 operations · 17 acting
api_count: 1
apis:
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Articles API from RRM Academy — 2 operation(s) for articles.
  name: RRM Academy Articles API
  slug: rrmacademy-org-articles-api
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Ask API from RRM Academy — 2 operation(s) for ask.
  name: RRM Academy Ask API
  slug: rrmacademy-org-ask-api
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Bulk API from RRM Academy — 1 operation(s) for bulk.
  name: RRM Academy Bulk API
  slug: rrmacademy-org-bulk-api
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Health API from RRM Academy — 1 operation(s) for health.
  name: RRM Academy Health API
  slug: rrmacademy-org-health-api
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Mcp API from RRM Academy — 1 operation(s) for mcp.
  name: RRM Academy MCP API
  slug: rrmacademy-org-mcp-api
- baseURL: https://mcp.rrmacademy.org
  baseurl_source: declared
  description: The Mutations API from RRM Academy — 8 operation(s) for mutations.
  name: RRM Academy Mutations API
  slug: rrmacademy-org-mutations-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/rrmacademy-org/capabilities/rrmacademy-org-capability-edges.yml
  title: RRM Academy Business Capability Map
  type: CapabilityMap
  url: capabilities/rrmacademy-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rrmacademy-org/agentic-access/rrmacademy-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rrmacademy-org-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rrmacademy-org/plans/rrmacademy-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rrmacademy-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/rules/rrmacademy-org-rules.yml
  title: ''
  type: Spectral
  url: rules/rrmacademy-org-rules.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/json-ld/rrmacademy-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rrmacademy-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/vocabulary/rrmacademy-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rrmacademy-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rrmacademy-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/data-model/rrmacademy-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rrmacademy-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/conventions/rrmacademy-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rrmacademy-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/conventions/rrmacademy-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rrmacademy-org-conventions.yml
- group: start
  href: https://artifacts.apis.io/rrmacademy-org/sandbox/rrmacademy-org-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rrmacademy-org-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/rrmacademy-org/security/rrmacademy-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rrmacademy-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rrmacademy-org/authentication/rrmacademy-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rrmacademy-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/errors/rrmacademy-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rrmacademy-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rrmacademy-org/conformance/rrmacademy-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rrmacademy-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rrmacademy-org/llms/rrmacademy-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rrmacademy-org-llms.txt
- group: other
  href: https://artifacts.apis.io/rrmacademy-org/a2a/rrmacademy-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rrmacademy-org-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rrmacademy-org/mcp/rrmacademy-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rrmacademy-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rrmacademy-org/well-known/rrmacademy-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rrmacademy-org-security.txt
- group: agent
  href: https://artifacts.apis.io/rrmacademy-org/well-known/rrmacademy-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rrmacademy-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/rrmacademy-org/hosts/rrmacademy-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rrmacademy-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/rrmacademy-org/vendors/rrmacademy-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rrmacademy-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rrmacademy.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rrmacademy.org/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://rrmacademy.org/press/
- group: start
  title: ''
  type: Login
  url: https://rrmacademy.org/login/
- group: docs
  title: ''
  type: Documentation
  url: https://rrmacademy.org/guides/
- group: docs
  title: ''
  type: APIReference
  url: https://rrmacademy.org/connect/
- group: auth
  href: https://artifacts.apis.io/rrmacademy-org/security/rrmacademy-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rrmacademy-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rrmacademy-org/security/rrmacademy-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rrmacademy-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rrmacademy.org/
created: '2026-11-24'
description: RRM Academy is a nonprofit educational platform dedicated to restorative reproductive medicine, providing evidence‑based resources, scholarly articles, and AI‑enabled tools to help clinicians and patients understand and treat underlying causes of reproductive disorders. The site hosts a large library of peer‑reviewed research, offers courses, guides, and community support, and publishes a free Model Context Protocol (MCP) connector for AI assistants to access its content.
image: https://rrmacademy.org/og/homepage.png?v=v17
json_schemas:
- name: ArticleList
  property_count: 6
  slug: rrmacademy-org-article-list
- name: AskResponse
  property_count: 3
  slug: rrmacademy-org-ask-response
- name: BulkArticleResponse
  property_count: 4
  slug: rrmacademy-org-bulk-article-response
- name: JsonRpcRequest
  property_count: 4
  slug: rrmacademy-org-json-rpc-request
- name: SandboxAskResponse
  property_count: 3
  slug: rrmacademy-org-sandbox-ask-response
- name: SignupRequest
  property_count: 6
  slug: rrmacademy-org-signup-request
jsonld:
- class_count: 16
  name: Rrmacademy Org Context
  property_count: 55
  slug: rrmacademy-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at rrmacademy.org.
  name: RRM Academy MCP Server
  slug: rrmacademy-org-mcp-yml
modified: '2026-11-24'
name: RRM Academy
nav: Providers
network: true
overview: 'RRM Academy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Articles API, Ask API, Bulk API, and 3 more. Tagged areas include Education, Health, Reproductive Medicine, Non-Profit, and Community.


  The RRM Academy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RRM Academy''s developer surface includes sandbox, authentication, documentation, API reference, and 27 more developer resources.'
plans:
- name: RRM Academy Plans Pricing
  plan_count: 5
  slug: rrmacademy-org-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: RRM Academy API Rules
  rule_count: 64
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 7
  slug: rrmacademy-org-rules
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 12.1
      score: 26.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.5
    developer_ergonomics: 36.6
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: RRM Academy Authentication
  slug: rrmacademy-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: RRM Academy Domain Security
  slug: rrmacademy-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RRM Academy Vulnerability Disclosure
  slug: rrmacademy-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: rrmacademy-org-ask-research
  slug: rrmacademy-org-ask-research
  url: https://artifacts.apis.io/rrmacademy-org/skills/rrmacademy-org-ask-research.md
- name: rrmacademy-org-community-post-management
  slug: rrmacademy-org-community-post-management
  url: https://artifacts.apis.io/rrmacademy-org/skills/rrmacademy-org-community-post-management.md
slug: rrmacademy-org
tags:
- Education
- Health
- Reproductive Medicine
- Non-Profit
- Community
website: https://rrmacademy.org/
---
