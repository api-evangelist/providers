---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Radix Wiki Agentic Access
  operation_count: 16
  slug: radix-wiki-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Auth API from Radix Wiki — 2 operation(s) for auth.
  name: Radix Wiki Auth API
  slug: radix-wiki-auth-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Comments API from Radix Wiki — 1 operation(s) for comments.
  name: Radix Wiki Comments API
  slug: radix-wiki-comments-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Leaderboard API from Radix Wiki — 1 operation(s) for leaderboard.
  name: Radix Wiki Leaderboard API
  slug: radix-wiki-leaderboard-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Llms.txt API from Radix Wiki — 1 operation(s) for llms.txt.
  name: Radix Wiki Llms.txt API
  slug: radix-wiki-llms-txt-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Mcp API from Radix Wiki — 1 operation(s) for mcp.
  name: Radix Wiki MCP API
  slug: radix-wiki-mcp-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Upload API from Radix Wiki — 1 operation(s) for upload.
  name: Radix Wiki Upload API
  slug: radix-wiki-upload-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Users API from Radix Wiki — 1 operation(s) for users.
  name: Radix Wiki Users API
  slug: radix-wiki-users-api
- baseURL: https://radix.wiki
  baseurl_source: declared
  description: The Wiki API from Radix Wiki — 3 operation(s) for wiki.
  name: Radix Wiki Wiki API
  slug: radix-wiki-wiki-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/radix-wiki/capabilities/radix-wiki-capability-edges.yml
  title: Radix Wiki Business Capability Map
  type: CapabilityMap
  url: capabilities/radix-wiki-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/radix-wiki/agentic-access/radix-wiki-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/radix-wiki-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/radix-wiki/rules/radix-wiki-rules.yml
  title: ''
  type: Spectral
  url: rules/radix-wiki-rules.yml
- group: design
  href: https://artifacts.apis.io/radix-wiki/json-ld/radix-wiki-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/radix-wiki-context.jsonld
- group: design
  href: https://artifacts.apis.io/radix-wiki/vocabulary/radix-wiki-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/radix-wiki-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/radix-wiki/data-model/radix-wiki-data-model.yml
  title: ''
  type: DataModel
  url: data-model/radix-wiki-data-model.yml
- group: auth
  href: https://artifacts.apis.io/radix-wiki/authentication/radix-wiki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/radix-wiki-authentication.yml
- group: design
  href: https://artifacts.apis.io/radix-wiki/errors/radix-wiki-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/radix-wiki-problem-types.yml
- group: design
  href: https://artifacts.apis.io/radix-wiki/conformance/radix-wiki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/radix-wiki-conformance.yml
- group: agent
  href: https://artifacts.apis.io/radix-wiki/llms/radix-wiki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/radix-wiki-llms.txt
- group: other
  href: https://artifacts.apis.io/radix-wiki/a2a/radix-wiki-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/radix-wiki-a2a.yml
- group: agent
  href: https://artifacts.apis.io/radix-wiki/mcp/radix-wiki-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/radix-wiki-mcp.yml
- group: other
  href: https://artifacts.apis.io/radix-wiki/hosts/radix-wiki-hosts.yml
  title: ''
  type: Hosts
  url: hosts/radix-wiki-hosts.yml
- group: other
  href: https://artifacts.apis.io/radix-wiki/vendors/radix-wiki-vendors.yml
  title: ''
  type: Vendors
  url: vendors/radix-wiki-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://radix.wiki/contents/tech/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://radix.wiki/developers/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://radix.wiki/llms.txt
- group: auth
  href: https://artifacts.apis.io/radix-wiki/security/radix-wiki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/radix-wiki-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://radix.wiki/
- group: docs
  title: ''
  type: Documentation
  url: https://radix.wiki/developers
- group: other
  title: ''
  type: Policy
  url: https://radix.wiki/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://radix.wiki/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://radix.wiki/privacy
- group: company
  title: ''
  type: Blog
  url: https://radix.wiki/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/radixdlt
created: '2026-11-22'
description: Radix Wiki is a community‑run knowledge hub for the Radix DLT ecosystem, providing comprehensive documentation, policy, and editorial content about the Radix public layer‑1 network, its token $XRD, the Scrypto SDK, and related DeFi applications. The site aggregates technical guides, developer resources, network status updates, and policy pages, serving developers, validators, and community members seeking up‑to‑date information on Radix.
image: https://radix.wiki/og?title=RADIX+Wiki&description=Radix+is+a+layer-1+protocol+built+for+DeFi%2C+founded+by+Dan+Hughes+and+running+on+Cerberus+consensus.+The+community+wiki+for+%24XRD%2C+Scrypto+and+the+Radix+Engine.&banner=https%3A%2F%2Fj9ytchrzkvqpcul7.public.blob.vercel-storage.com%2F7ae79db1-e809-4557-863c-d0794f4fe898.webp
json_schemas:
- name: Block
  property_count: 10
  slug: radix-wiki-block
- name: Page
  property_count: 8
  slug: radix-wiki-page
- name: PaginatedPages
  property_count: 5
  slug: radix-wiki-paginated-pages
jsonld:
- class_count: 3
  name: Radix Wiki Context
  property_count: 22
  slug: radix-wiki-context
layout: provider
mcp_servers:
- description: Remote MCP server at radix.wiki.
  name: Radix Wiki MCP Server
  slug: radix-wiki-mcp-yml
modified: '2026-11-22'
name: Radix Wiki
nav: Providers
network: true
overview: 'Radix Wiki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Comments API, Leaderboard API, and 5 more. Tagged areas include Blockchain, Decentralized Finance, Developer Documentation, Community, and Radix.


  The Radix Wiki catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Radix Wiki''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, engineering blog, and 19 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Radix Wiki API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: radix-wiki-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.74
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 65.4
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Radix Wiki Authentication
  slug: radix-wiki-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Radix Wiki Domain Security
  slug: radix-wiki-domain-security
  summary_line: TLSv1.3 · HSTS
slug: radix-wiki
tags:
- Blockchain
- Decentralized Finance
- Developer Documentation
- Community
- Radix
website: https://radix.wiki/
---
