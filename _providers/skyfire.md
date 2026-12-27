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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: Skyfire Agentic Access
  operation_count: 31
  slug: skyfire-agentic-access
  summary_line: 31 operations · 17 acting
api_count: 4
apis:
- description: REST API for AI-agent identity and payments. Buyer agents create kya, pay, and kya-pay tokens; seller agents introspect and charge tokens and manage seller services; enterprises manage users. Authenti
  name: Skyfire API
  slug: skyfire-api
- baseURL: https://api.skyfire.xyz
  baseurl_source: declared
  description: The Agents API from Skyfire — 6 operation(s) for agents.
  name: Skyfire Agents API
  phrasing_intents:
  - id: get-agents-wallet-balance
    intent: Check my agent wallet balance
    question: How much money is in my agent wallet?
  - id: get-agents-seller-services-all
    intent: List my seller services
    question: Which services have I listed as a seller agent?
  - id: create-agents-service-1
    intent: Create a seller service
    question: How do I list my agent's services?
  - id: get-agents-service
    intent: Get one of my seller services
    question: How do I look up a single service I offer?
  - id: update-agents-service
    intent: Update one of my seller services
    question: Can I raise the price of a service I already offer?
  - id: create-agents-service
    intent: Activate a seller service
    question: How do I turn on a service I've already listed?
  - id: deactivate-agents-service
    intent: Deactivate a seller service
    question: Can I stop a service I'm already selling?
  - id: get_apiv1agentsbalance-1
    intent: List my agent source IPs
    question: Which source IP addresses are configured for my agent?
  phrasing_ops: 9
  slug: skyfire-agents-api
- baseURL: https://api.skyfire.xyz
  baseurl_source: declared
  description: The Auth API from Skyfire — 1 operation(s) for auth.
  name: Skyfire Auth API
  phrasing_intents:
  - id: create-organization-user-session-token
    intent: Create a short-lived session token for a user
    question: How do I generate a session token for a user in my organization?
  phrasing_ops: 1
  slug: skyfire-auth-api
- baseURL: https://api.skyfire.xyz
  baseurl_source: declared
  conformant_ops: 3
  description: The Directory API from Skyfire — 5 operation(s) for directory.
  name: Skyfire Directory API
  phrasing_intents:
  - id: get-services-by-agent
    intent: List an agent's services
    question: Which services belong to a particular agent?
  - id: get-all-services
    intent: List all approved active services
    question: What services are currently approved and active?
  - id: get-services-by-tags
    intent: Search services by tag
    question: Which services carry a given tag?
  - id: get-service
    intent: Get a service's details
    question: How do I look up one service by its ID?
  - id: get-all-service-tags
    intent: List all service tags
    question: What tags can I search services by?
  phrasing_ops: 5
  slug: skyfire-directory-api
- baseURL: https://api.skyfire.xyz
  baseurl_source: declared
  description: The Organizations API from Skyfire — 10 operation(s) for organizations.
  name: Skyfire Organizations API
  phrasing_intents:
  - id: create-enterprise-user
    intent: Create a user in the organization
    question: How do I add a new employee to my organization?
  - id: get_api-v1-organizations-users
    intent: List users in the organization
    question: Who are the users in my organization?
  - id: get_api-v1-organizations-users-email
    intent: Look up an organization user by email
    question: How do I find a user in my organization by their email address?
  - id: get_api-v1-organizations-users-userid
    intent: Look up an organization user by ID
    question: How do I fetch an organization user when I only have their user ID?
  - id: patch_api-v1-organizations-users-userid-activate
    intent: Reactivate a deactivated organization user
    question: How do I bring a deactivated user back into my organization?
  - id: create-enterprise-user-2
    intent: Create a seller agent for a user
    question: How do I create a seller agent for one of my organization users?
  - id: post_api-v1-organizations-users-userid-agents-agentid-api-keys
    intent: Create an API key for an agent
    question: How do I generate a new API key for an agent?
  - id: get_api-v1-organizations-users-userid-agents-agentid-api-keys
    intent: List an agent's API keys
    question: Which API keys does a user's agent have?
  phrasing_ops: 12
  slug: skyfire-organizations-api
- baseURL: https://api.skyfire.xyz
  baseurl_source: declared
  description: The Tokens API from Skyfire — 4 operation(s) for tokens.
  name: Skyfire Tokens API
  phrasing_intents:
  - id: create-token
    intent: Create a buyer token
    question: How do I create a kya-pay token for a buyer agent?
  - id: charge-token
    intent: Charge a pay or kya-pay token
    question: How does a seller agent charge a buyer's pay or kya-pay token?
  - id: introspect-token
    intent: Check a buyer token's balance
    question: Is a buyer's token still usable and how much is left?
  - id: get-token-charges
    intent: List charges on a buyer token
    question: Which charges have been made against a buyer token?
  phrasing_ops: 4
  slug: skyfire-tokens-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/skyfire/capabilities/skyfire-capability-edges.yml
  title: Skyfire Business Capability Map
  type: CapabilityMap
  url: capabilities/skyfire-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/skyfire/agentic-access/skyfire-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/skyfire-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/skyfire/rules/skyfire-rules.yml
  title: ''
  type: Spectral
  url: rules/skyfire-rules.yml
- group: design
  href: https://artifacts.apis.io/skyfire/json-ld/skyfire-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/skyfire-context.jsonld
- group: design
  href: https://artifacts.apis.io/skyfire/vocabulary/skyfire-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/skyfire-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/skyfire/errors/skyfire-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skyfire-problem-types.yml
- group: other
  href: https://artifacts.apis.io/skyfire/hosts/skyfire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skyfire-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyfire/vendors/skyfire-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skyfire-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://skyfire.xyz/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://skyfire.xyz/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://skyfire.xyz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.skyfire.xyz
- group: docs
  title: ''
  type: Documentation
  url: https://docs.skyfire.xyz/docs/developer-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.skyfire.xyz/reference/skyfire-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.skyfire.xyz/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://skyfire.xyz/blog
- group: start
  title: ''
  type: SignUp
  url: https://app.skyfire.xyz
- group: start
  title: ''
  type: Login
  url: https://app.skyfire.xyz
- group: operate
  title: ''
  type: Support
  url: mailto:support@skyfire.xyz
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skyfire.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyfire.xyz/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skyfire-xyz
- group: auth
  href: https://artifacts.apis.io/skyfire/authentication/skyfire-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skyfire-authentication.yml
- group: agent
  href: https://artifacts.apis.io/skyfire/mcp/skyfire-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skyfire-mcp.yml
- group: agent
  href: https://artifacts.apis.io/skyfire/llms/skyfire-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyfire-llms.txt
- group: build
  href: https://artifacts.apis.io/skyfire/packages/skyfire-packages.yml
  title: ''
  type: Packages
  url: packages/skyfire-packages.yml
- group: build
  href: https://artifacts.apis.io/skyfire/packages/skyfire-packages.yml
  title: ''
  type: SDKs
  url: packages/skyfire-packages.yml
- group: agent
  href: https://artifacts.apis.io/skyfire/well-known/skyfire-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyfire-well-known.yml
- group: design
  href: https://artifacts.apis.io/skyfire/errors/skyfire-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/skyfire-error-codes.yml
- group: design
  href: https://artifacts.apis.io/skyfire/conformance/skyfire-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skyfire-conformance.yml
- group: design
  href: https://artifacts.apis.io/skyfire/lifecycle/skyfire-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skyfire-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/skyfire/conventions/skyfire-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skyfire-conventions.yml
- group: start
  href: https://artifacts.apis.io/skyfire/sandbox/skyfire-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/skyfire-sandbox.yml
- group: design
  href: https://artifacts.apis.io/skyfire/components/skyfire-components.yml
  title: ''
  type: Components
  url: components/skyfire-components.yml
- group: design
  href: https://artifacts.apis.io/skyfire/data-model/skyfire-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skyfire-data-model.yml
- group: auth
  href: https://artifacts.apis.io/skyfire/security/skyfire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyfire-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/skyfire/skills/skyfire-skyfire.md
  title: ''
  type: AgentSkill
  url: skills/skyfire-skyfire.md
- group: commercial
  href: https://artifacts.apis.io/skyfire/terms/skyfire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skyfire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skyfire/privacy/skyfire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skyfire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skyfire/eligibility/skyfire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skyfire-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skyfire/data-license/skyfire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skyfire-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/skyfire-xyz/skills
created: '2026-07-17'
description: Skyfire is the open identity and payments layer for AI agents. It lets AI agents securely create accounts, verify a real-world identity (Know Your Agent, KYA), and autonomously pay for digital services using token-based authentication and stablecoin settlement. Developers use Skyfire to monetize APIs, tools, MCP servers, and content directly to agents. The platform issues three signed, interoperable KYAPay token types — kya (identity), pay (payment), and kya-pay (combined) — that buyer agents present to seller services over a simple REST API and a hosted MCP server. Sellers validate and charge tokens, discover services, and manage seller-service lifecycles, while enterprises manage users and agents through admin APIs. Skyfire is backed by DCVC, Lightspeed Venture Partners, and Trinity Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skyfire.png
json_schemas:
- name: DirectoryService
  property_count: 17
  slug: skyfire-directory-service
- name: OrganizationUser
  property_count: 8
  slug: skyfire-organization-user
- name: SellerService
  property_count: 21
  slug: skyfire-seller-service
jsonld:
- class_count: 3
  name: Skyfire Context
  property_count: 27
  slug: skyfire-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.skyfire.xyz over HTTP.
  name: Skyfire MCP Server
  slug: skyfire
modified: '2026-10-06'
name: Skyfire
nav: Providers
network: true
overview: 'Skyfire publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Agents API, Auth API, Directory API, and 3 more. Tagged areas include Company, AI Agents, Agentic Payments, Identity, and Payments.


  The Skyfire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Skyfire''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, support, authentication, and 35 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Skyfire API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: skyfire-rules
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.66
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 73.8
    developer_ergonomics: 60.5
    discoverability: 80.0
    operational_transparency: 4.8
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skyfire/skyfire-2026-09-02T155756.png
security:
- kind: authentication
  name: Skyfire Authentication
  slug: skyfire-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Skyfire Domain Security
  slug: skyfire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: skyfire
  slug: skyfire-AGENTS
  url: https://artifacts.apis.io/skyfire/skills/skyfire-AGENTS.md
- name: skyfire
  slug: skyfire-skyfire
  url: https://artifacts.apis.io/skyfire/skills/skyfire-skyfire.md
slug: skyfire
tags:
- Company
- AI Agents
- Agentic Payments
- Identity
- Payments
- Authentication
- Stablecoins
- MCP
- Agentic Commerce
- Know Your Agent
website: https://skyfire.xyz
---
