---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Awesome Tools Agentic Access
  operation_count: 2
  slug: awesome-tools-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: The Agent API from Awesome Tools — 1 operation(s) for agent.
  name: Awesome Tools Agent API
  slug: awesome-tools-agent-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/awesome-tools/agentic-access/awesome-tools-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awesome-tools-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/awesome-tools/plans/awesome-tools-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awesome-tools-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awesome-tools/rules/awesome-tools-rules.yml
  title: ''
  type: Spectral
  url: rules/awesome-tools-rules.yml
- group: design
  href: https://artifacts.apis.io/awesome-tools/json-ld/awesome-tools-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awesome-tools-context.jsonld
- group: design
  href: https://artifacts.apis.io/awesome-tools/vocabulary/awesome-tools-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awesome-tools-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/awesome-tools/data-model/awesome-tools-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awesome-tools-data-model.yml
- group: design
  href: https://artifacts.apis.io/awesome-tools/conformance/awesome-tools-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awesome-tools-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awesome-tools/llms/awesome-tools-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awesome-tools-llms.txt
- group: agent
  href: https://artifacts.apis.io/awesome-tools/mcp/awesome-tools-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/awesome-tools-mcp.yml
- group: agent
  href: https://artifacts.apis.io/awesome-tools/well-known/awesome-tools-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awesome-tools-well-known.yml
- group: other
  href: https://artifacts.apis.io/awesome-tools/hosts/awesome-tools-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awesome-tools-hosts.yml
- group: other
  href: https://artifacts.apis.io/awesome-tools/vendors/awesome-tools-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awesome-tools-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awesome.tools/tags/privacy
- group: start
  title: ''
  type: Login
  url: https://awesome.tools/auth/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://awesome.tools/tags/developers
- group: company
  title: ''
  type: Blog
  url: https://awesome.tools/blog
- group: docs
  title: ''
  type: APIReference
  url: https://awesome.tools/llms.txt
- group: auth
  href: https://artifacts.apis.io/awesome-tools/security/awesome-tools-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awesome-tools-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awesome.tools
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://awesome.tools/mcp
  - status: 200
    url: https://awesome.tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Awesome Tools is a public software directory that provides honest reviews, pricing, and limits for AI and SaaS tools. It offers a keyless Streamable HTTP MCP server for searching curated tools, browsing categories and tags, submitting new products, and verifying backlink badges. The platform also supplies an OpenAPI description for its agent submission API and detailed documentation for developers.
image: https://awesome.tools/api/og?description=Honest+software+reviews+with+real+prices+and+limits.+See+the+best+AI+tools,+productivity+apps,+browsers,+and+more,+ranked+by+category.&title=Software+Reviews+%26+Best+Apps+by+Category+|+Awesome+Tools
json_schemas:
- name: SubmissionCreated
  property_count: 5
  slug: awesome-tools-submission-created
- name: SubmissionRequirements
  property_count: 0
  slug: awesome-tools-submission-requirements
jsonld:
- class_count: 5
  name: Awesome Tools Context
  property_count: 24
  slug: awesome-tools-context
layout: provider
mcp_servers:
- description: Remote MCP server at awesome.tools.
  name: Awesome Tools MCP Server
  slug: awesome-tools-mcp-yml
modified: '2026-11-08'
name: Awesome Tools
nav: Providers
network: true
overview: 'Awesome Tools publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Software Directory, AI Tools, Software-as-a-Service, Reviews, and OpenAPI.


  The Awesome Tools catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Awesome Tools'' developer surface includes engineering blog, API reference, and 17 more developer resources.'
plans:
- name: Awesome Tools Plans Pricing
  plan_count: 9
  slug: awesome-tools-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Awesome Tools API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: awesome-tools-rules
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.91
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 58.1
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/awesome-tools/awesome-tools-2026-12-08T193527.png
security:
- kind: domain-security
  name: Awesome Tools Domain Security
  slug: awesome-tools-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: awesome-tools
tags:
- Software Directory
- AI Tools
- Software-as-a-Service
- Reviews
- OpenAPI
website: https://awesome.tools
---
