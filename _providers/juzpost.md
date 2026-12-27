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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: JuzPost Agentic Access
  operation_count: 13
  slug: juzpost-agentic-access
  summary_line: 13 operations · 6 acting
api_count: 1
apis:
- baseURL: https://www.juzpost.com/api/cli/v1
  baseurl_source: declared
  description: Connected social accounts and the named groups that bundle them.
  name: JuzPost Accounts API
  slug: juzpost-accounts-api
- baseURL: https://www.juzpost.com/api/cli/v1
  baseurl_source: declared
  description: Who the calling token belongs to, and what its plan allows.
  name: JuzPost Identity API
  slug: juzpost-identity-api
- baseURL: https://www.juzpost.com/api/cli/v1
  baseurl_source: declared
  description: Create, read, update, and delete draft posts.
  name: JuzPost Posts API
  slug: juzpost-posts-api
- baseURL: https://www.juzpost.com/api/cli/v1
  baseurl_source: declared
  description: Put drafts on a publishing timer, one post at a time or in bulk.
  name: JuzPost Scheduling API
  slug: juzpost-scheduling-api
- baseURL: https://www.juzpost.com/api/cli/v1
  baseurl_source: declared
  description: Presigned direct-to-R2 media upload and download URLs.
  name: JuzPost Storage API
  slug: juzpost-storage-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/juzpost/capabilities/juzpost-capability-edges.yml
  title: JuzPost Business Capability Map
  type: CapabilityMap
  url: capabilities/juzpost-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/juzpost/agentic-access/juzpost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juzpost-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/juzpost/rules/juzpost-rules.yml
  title: ''
  type: Spectral
  url: rules/juzpost-rules.yml
- group: design
  href: https://artifacts.apis.io/juzpost/json-ld/juzpost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/juzpost-context.jsonld
- group: design
  href: https://artifacts.apis.io/juzpost/vocabulary/juzpost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/juzpost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/juzpost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/juzpost/data-model/juzpost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/juzpost-data-model.yml
- group: design
  href: https://artifacts.apis.io/juzpost/errors/juzpost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/juzpost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/juzpost/conformance/juzpost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juzpost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/juzpost/llms/juzpost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juzpost-llms.txt
- group: agent
  href: https://artifacts.apis.io/juzpost/mcp/juzpost-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/juzpost-mcp.yml
- group: agent
  href: https://artifacts.apis.io/juzpost/well-known/juzpost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juzpost-well-known.yml
- group: other
  href: https://artifacts.apis.io/juzpost/hosts/juzpost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juzpost-hosts.yml
- group: other
  href: https://artifacts.apis.io/juzpost/vendors/juzpost-vendors.yml
  title: ''
  type: Vendors
  url: vendors/juzpost-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.juzpost.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.juzpost.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JiivaDurai
- group: auth
  href: https://artifacts.apis.io/juzpost/authentication/juzpost-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juzpost-authentication.yml
- group: auth
  href: https://artifacts.apis.io/juzpost/security/juzpost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juzpost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.juzpost.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.juzpost.com/docs
- group: operate
  title: ''
  type: Support
  url: https://www.juzpost.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.juzpost.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.juzpost.com/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.juzpost.com/sign-up
- group: start
  title: ''
  type: SignUp
  url: https://www.juzpost.com/sign-up
created: '2026-11-08'
description: JuzPost is a free social media scheduler that lets users create, edit, and schedule posts across multiple platforms including YouTube, TikTok, Instagram, Facebook, X, LinkedIn, Pinterest, Threads, Bluesky, Tumblr, and WordPress. It offers AI‑assisted content generation, media uploads, and smart‑scheduling features. Plans start at $0 with paid tiers for additional automation and analytics, and the service provides a REST API (base https://www.juzpost.com/api/cli/v1) secured with Bearer tokens for programmatic draft creation, media upload, and post scheduling.
image: https://cdn.juzpost.com/og/site.png
json_schemas:
- name: AccountPage
  property_count: 2
  slug: juzpost-account-page
- name: CreatePostRequest
  property_count: 7
  slug: juzpost-create-post-request
- name: GroupPage
  property_count: 2
  slug: juzpost-group-page
- name: Group
  property_count: 5
  slug: juzpost-group
- name: Me
  property_count: 9
  slug: juzpost-me
- name: Post
  property_count: 12
  slug: juzpost-post
- name: PresignRequest
  property_count: 6
  slug: juzpost-presign-request
- name: SchedulePostRequest
  property_count: 11
  slug: juzpost-schedule-post-request
- name: SmartScheduleRequest
  property_count: 7
  slug: juzpost-smart-schedule-request
jsonld:
- class_count: 34
  name: Juzpost Context
  property_count: 100
  slug: juzpost-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.juzpost.com.
  name: JuzPost MCP Server
  slug: juzpost-mcp-yml
modified: '2026-11-08'
name: JuzPost
nav: Providers
network: true
overview: 'JuzPost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Identity API, Posts API, and 2 more. Tagged areas include Social Media, Scheduling, Automation, Artificial Intelligence, and Marketing.


  The JuzPost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JuzPost''s developer surface includes authentication, documentation, support, engineering blog, pricing, getting-started guide, signup flow, and 19 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: JuzPost API Rules
  rule_count: 62
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 4
  slug: juzpost-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 78.7
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/juzpost/juzpost-2026-12-08T222250.png
security:
- kind: authentication
  name: JuzPost Authentication
  slug: juzpost-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: JuzPost Domain Security
  slug: juzpost-domain-security
  summary_line: TLSv1.3 · DMARC
slug: juzpost
tags:
- Social Media
- Scheduling
- Automation
- Artificial Intelligence
- Marketing
website: https://www.juzpost.com
---
