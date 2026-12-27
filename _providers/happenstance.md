---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Happenstance Agentic Access
  operation_count: 17
  slug: happenstance-agentic-access
  summary_line: 17 operations · 5 acting
api_count: 2
apis:
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The chat API from Happenstance, for chat.
  name: Happenstance Chat API
  slug: happenstance-chat-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Groups API from Happenstance, for groups.
  name: Happenstance Groups API
  slug: happenstance-groups-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Health API from Happenstance, for health.
  name: Happenstance Health API
  slug: happenstance-health-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Livez API from Happenstance, for livez.
  name: Happenstance Livez API
  slug: happenstance-livez-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Research API from Happenstance, for research.
  name: Happenstance Research API
  slug: happenstance-research-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Search API from Happenstance, for search.
  name: Happenstance Search API
  slug: happenstance-search-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Usage API from Happenstance, for usage.
  name: Happenstance Usage API
  slug: happenstance-usage-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Users API from Happenstance, for users.
  name: Happenstance Users API
  slug: happenstance-users-api
- baseURL: https://api.happenstance.ai
  baseurl_source: declared
  description: The Validate Key API from Happenstance, for validate key.
  name: Happenstance Validate Key API
  slug: happenstance-validate-key-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/happenstance/agentic-access/happenstance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/happenstance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/happenstance/rate-limits/happenstance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/happenstance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/happenstance/plans/happenstance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/happenstance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/happenstance/rules/happenstance-rules.yml
  title: ''
  type: Spectral
  url: rules/happenstance-rules.yml
- group: design
  href: https://artifacts.apis.io/happenstance/json-ld/happenstance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/happenstance-context.jsonld
- group: design
  href: https://artifacts.apis.io/happenstance/vocabulary/happenstance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/happenstance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/happenstance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/happenstance/data-model/happenstance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/happenstance-data-model.yml
- group: build
  href: https://artifacts.apis.io/happenstance/cli/happenstance-cli.yml
  title: ''
  type: CLI
  url: cli/happenstance-cli.yml
- group: operate
  href: https://artifacts.apis.io/happenstance/changelog/happenstance-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/happenstance-changelog.yml
- group: design
  href: https://artifacts.apis.io/happenstance/conventions/happenstance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/happenstance-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://happenstance.ai/security
- group: design
  href: https://artifacts.apis.io/happenstance/lifecycle/happenstance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/happenstance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/happenstance/errors/happenstance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/happenstance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/happenstance/conformance/happenstance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/happenstance-conformance.yml
- group: other
  href: https://artifacts.apis.io/happenstance/overlays/happenstance-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/happenstance-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/happenstance/llms/happenstance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/happenstance-llms.txt
- group: other
  href: https://artifacts.apis.io/happenstance/a2a/happenstance-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/happenstance-a2a.yml
- group: build
  href: https://artifacts.apis.io/happenstance/mcp/happenstance-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/happenstance-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/happenstance/mcp/happenstance-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/happenstance-mcp.yml
- group: agent
  href: https://artifacts.apis.io/happenstance/well-known/happenstance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/happenstance-well-known.yml
- group: other
  href: https://artifacts.apis.io/happenstance/hosts/happenstance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/happenstance-hosts.yml
- group: build
  href: https://artifacts.apis.io/happenstance/integrations/happenstance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/happenstance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/happenstance/vendors/happenstance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/happenstance-vendors.yml
- group: build
  href: https://artifacts.apis.io/happenstance/packages/happenstance-packages.yml
  title: ''
  type: SDKs
  url: packages/happenstance-packages.yml
- group: build
  href: https://artifacts.apis.io/happenstance/packages/happenstance-packages.yml
  title: ''
  type: Packages
  url: packages/happenstance-packages.yml
- group: auth
  href: https://artifacts.apis.io/happenstance/authentication/happenstance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/happenstance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/happenstance/security/happenstance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/happenstance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/happenstance/security/happenstance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/happenstance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/happenstance/security/happenstance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/happenstance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://happenstance.ai
- group: company
  title: ''
  type: About
  url: https://happenstance.ai/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://happenstance.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://developer.happenstance.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.happenstance.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.happenstance.ai/quickstart
- group: build
  title: ''
  type: CLI
  url: https://developer.happenstance.ai/cli/install
- group: agent
  title: ''
  type: MCP
  url: https://developer.happenstance.ai/mcp/connect
- group: agent
  title: ''
  type: LLMsTxt
  url: https://developer.happenstance.ai/llms.txt
- group: docs
  title: ''
  type: Guides
  url: https://happenstance.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://happenstance.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://happenstance.ai/signup
- group: operate
  title: ''
  type: Support
  url: https://happenstance.ai/contact
- group: auth
  title: ''
  type: Security
  url: https://happenstance.ai/security
- group: start
  title: ''
  type: TrustPortal
  url: https://trust.happenstance.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://happenstance.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://happenstance.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://happenstance.ai/careers
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/happenstance-ai
- group: other
  title: ''
  type: X
  url: https://x.com/happenstanceai
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/4YV5Sxd534
created: '2026-12-16'
description: Happenstance is an AI-powered people search engine over your own network, built in San Francisco and backed by Y Combinator. Users connect Gmail, Outlook, Google Calendar, Google Contacts, LinkedIn, X and Instagram, and Happenstance scores relationships and answers plain-English questions about who they know and who can make a warm introduction, for sales, recruiting, job seeking and fundraising. For developers it publishes a REST API with an OpenAPI specification, a remote MCP server with connectors for ChatGPT, Claude and Claude Code, and a command-line interface for building agents on network search.
image: https://happenstance.ai/opengraph/og.png
json_schemas:
- name: ChatTurnV1
  property_count: 14
  slug: happenstance-chat-turn-v1
- name: GetChatResponseV1
  property_count: 13
  slug: happenstance-get-chat-response-v1
- name: GetSearchResponseV1
  property_count: 15
  slug: happenstance-get-search-response-v1
- name: GetUsageResponseV1
  property_count: 6
  slug: happenstance-get-usage-response-v1
- name: SendChatMessageResponseV1
  property_count: 7
  slug: happenstance-send-chat-message-response-v1
- name: UserV1
  property_count: 6
  slug: happenstance-user-v1
jsonld:
- class_count: 61
  name: Happenstance Context
  property_count: 175
  slug: happenstance-context
layout: provider
mcp_servers:
- description: Official hosted remote MCP server from Happenstance. It lets AI assistants use Happenstance Chat, search the user's network and research people. The tool list below is the provider's DOCUMENTED tool t
  name: Happenstance MCP Server
  slug: happenstance-mcp-server
modified: '2026-12-16'
name: Happenstance
nav: Providers
network: true
overview: 'Happenstance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Chat API, Groups API, Health API, and 6 more. Tagged areas include Company, People Search, Artificial Intelligence, Networking, and Warm Introductions.


  The Happenstance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Happenstance''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 44 more developer resources.'
plans:
- name: Happenstance Plans Pricing
  plan_count: 3
  slug: happenstance-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Happenstance Rate Limits
  slug: happenstance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Happenstance API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: happenstance-rules
score:
  band: exemplar
  composite: 69.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.86
  coverage:
    artifact_dirs: 30
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 10.1
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 73.6
    developer_ergonomics: 71.5
    discoverability: 85.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 66.7
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Happenstance Authentication
  slug: happenstance-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Happenstance Domain Security
  slug: happenstance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Happenstance Vulnerability Disclosure
  slug: happenstance-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Happenstance Trust Center
  slug: happenstance-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: chat-for-intros
  slug: happenstance-chat-for-intros
  url: https://artifacts.apis.io/happenstance/skills/happenstance-chat-for-intros.md
- name: research-a-person
  slug: happenstance-research-a-person
  url: https://artifacts.apis.io/happenstance/skills/happenstance-research-a-person.md
- name: search-your-network
  slug: happenstance-search-your-network
  url: https://artifacts.apis.io/happenstance/skills/happenstance-search-your-network.md
slug: happenstance
tags:
- Company
- People Search
- Artificial Intelligence
- Networking
- Warm Introductions
- Sales
- Recruiting
- MCP
- Y Combinator
website: https://happenstance.ai
---
