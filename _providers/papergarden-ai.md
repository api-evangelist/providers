---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: Papergarden Agentic Access
  operation_count: 33
  slug: papergarden-ai-agentic-access
  summary_line: 33 operations · 23 acting
api_count: 1
apis:
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Books API from Papergarden, for books.
  name: Papergarden Books API
  slug: papergarden-ai-books-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Credits API from Papergarden, for credits.
  name: Papergarden Credits API
  slug: papergarden-ai-credits-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Feedback API from Papergarden, for feedback.
  name: Papergarden Feedback API
  slug: papergarden-ai-feedback-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Guide API from Papergarden, for guide.
  name: Papergarden Guide API
  slug: papergarden-ai-guide-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Image Jobs API from Papergarden, for image jobs.
  name: Papergarden Image Jobs API
  slug: papergarden-ai-image-jobs-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Images API from Papergarden, for images.
  name: Papergarden Images API
  slug: papergarden-ai-images-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Orders API from Papergarden, for orders.
  name: Papergarden Orders API
  slug: papergarden-ai-orders-api
- baseURL: https://papergarden.ai/api/v1
  baseurl_source: declared
  description: The Shared API from Papergarden, for shared.
  name: Papergarden Shared API
  slug: papergarden-ai-shared-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/papergarden-ai/agentic-access/papergarden-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/papergarden-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/papergarden-ai/rules/papergarden-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/papergarden-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/papergarden-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/papergarden-ai/errors/papergarden-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/papergarden-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/papergarden-ai/conformance/papergarden-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/papergarden-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/papergarden-ai/llms/papergarden-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/papergarden-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/papergarden-ai/mcp/papergarden-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/papergarden-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/papergarden-ai/well-known/papergarden-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/papergarden-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/papergarden-ai/hosts/papergarden-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/papergarden-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/papergarden-ai/vendors/papergarden-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/papergarden-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://papergarden.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://papergarden.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://papergarden.ai/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://dev.papergarden.ai/
- group: auth
  href: https://artifacts.apis.io/papergarden-ai/scopes/papergarden-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/papergarden-ai-scopes.yml
- group: auth
  href: https://artifacts.apis.io/papergarden-ai/authentication/papergarden-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/papergarden-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/papergarden-ai/security/papergarden-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/papergarden-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://papergarden.ai
- group: docs
  title: ''
  type: Documentation
  url: https://papergarden.ai/skill.md
created: '2026-12-06'
description: Papergarden offers a personalized children's picture book service where users can create a custom story starring their child, generated via AI chat and available as a printed hardcover. The platform provides an OpenAPI for integration, an MCP endpoint for remote tool access, and documentation for developers. It aims to combine creative storytelling with seamless ordering and printing.
image: https://papergarden.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at papergarden.ai.
  name: Papergarden MCP Server
  slug: papergarden-ai-mcp-yml
modified: '2026-12-06'
name: Papergarden
nav: Providers
network: true
overview: 'Papergarden publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Books API, Credits API, Feedback API, and 5 more. Tagged areas include Company, Artificial Intelligence, Children, Storytelling, and Printing.


  The Papergarden catalog on APIs.io includes 1 Spectral governance ruleset.


  Papergarden''s developer surface includes support, API reference, authentication, documentation, and 15 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Papergarden API Rules
  rule_count: 53
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 3
  slug: papergarden-ai-rules
scopes:
- name: Papergarden Scopes
  scope_count: 4
  slug: papergarden-ai-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.36
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 53.1
    developer_ergonomics: 38.8
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Papergarden Authentication
  slug: papergarden-ai-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Papergarden Domain Security
  slug: papergarden-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-book
  slug: papergarden-ai-create-book
  url: https://artifacts.apis.io/papergarden-ai/skills/papergarden-ai-create-book.md
slug: papergarden-ai
tags:
- Company
- Artificial Intelligence
- Children
- Storytelling
- Printing
website: https://papergarden.ai
---
