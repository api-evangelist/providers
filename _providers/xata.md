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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: Xata Agentic Access
  operation_count: 66
  slug: xata-agentic-access
  summary_line: 66 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for managing API keys, including creation, listing, and deletion
  name: Xata API Keys API
  phrasing_intents:
  - id: listOrganizationAPIKeys
    intent: List an organization's API keys
    question: Which API keys exist for my Xata organization?
  - id: createOrganizationAPIKey
    intent: Create an organization API key
    question: How do I generate a new API key for my organization?
  - id: deleteOrganizationAPIKeys
    intent: Delete several organization API keys at once
    question: Can I revoke multiple organization API keys in one request?
  - id: listUserAPIKeys
    intent: List my own API keys
    question: What API keys have I created for myself?
  - id: createUserAPIKey
    intent: Create a personal API key
    question: How do I create an API key tied to my own account?
  - id: deleteUserAPIKeys
    intent: Delete several of my own API keys at once
    question: Can I revoke several of my own API keys in one request?
  phrasing_ops: 6
  slug: xata-api-keys-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Internal organization billing operations
  name: Xata Billing API
  phrasing_intents:
  - id: createBillingCheckoutSession
    intent: Start card billing for an organization
    question: How do I get an organization's card billing set up?
  - id: createBillingPaymentMethodSession
    intent: Add or update an organization's payment method
    question: How do I add a card to an organization's billing?
  - id: getBillingCustomer
    intent: Get an organization's billing customer details
    question: What billing email and address does an organization have?
  - id: updateBillingCustomer
    intent: Update an organization's billing details
    question: How do I change the billing email on an organization?
  - id: getBillingInvoices
    intent: List an organization's billing invoices
    question: What invoices has an organization been billed for?
  - id: getBillingUpcomingInvoice
    intent: Get the upcoming invoice for an organization
    question: What will an organization's next bill be?
  phrasing_ops: 6
  slug: xata-billing-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for managing database branches within projects, including creation, configuration, and deletion
  name: Xata Branches API
  phrasing_intents:
  - id: listBranches
    intent: List a project's branches
    question: Which branches exist in my Xata project?
  - id: createBranch
    intent: Create a branch
    question: How do I create a new branch from an existing parent?
  - id: describeBranch
    intent: Get details of a branch
    question: What is the status of a particular branch?
  - id: updateBranch
    intent: Update a branch's configuration
    question: How do I scale replicas or change the instance type of a branch?
  - id: deleteBranch
    intent: Delete a branch
    question: How do I permanently delete a branch and its data?
  - id: getBranchCredentials
    intent: Get a branch's database credentials
    question: Where do I find the database credentials for a branch?
  - id: rotateBranchCredentials
    intent: Rotate a branch's database credentials
    question: How do I rotate the database user credentials for a branch?
  - id: branchMetrics
    intent: Get time-series metrics for a branch
    question: What does CPU and memory usage look like for a branch over time?
  phrasing_ops: 11
  slug: xata-branches-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: PostgreSQL connectivity via HTTP SQL, WebSocket wire protocol proxy, and native wire protocol.
  name: Xata Gateway API
  phrasing_intents:
  - id: query
    intent: Run SQL queries over the HTTP gateway
    question: How do I run a raw SQL query against my Xata branch through the HTTP gateway?
  - id: websocket
    intent: Proxy the PostgreSQL wire protocol over WebSocket
    question: Can I connect to my PostgreSQL branch over WebSocket instead of HTTP?
  phrasing_ops: 2
  slug: xata-gateway-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for managing GitHub App installation mappings
  name: Xata GitHub App API
  phrasing_intents:
  - id: listGithubAppInstallations
    intent: List GitHub App installations for an org
    question: Which GitHub App installations exist for my organization?
  - id: createGithubAppInstallation
    intent: Install a GitHub App for an org
    question: How do I install a GitHub App on my organization?
  - id: updateGithubAppInstallation
    intent: Update a GitHub App installation mapping
    question: Can I change the GitHub App installation ID on an existing mapping?
  - id: getGithubRepository
    intent: Get the GitHub repo mapped to a branch
    question: Which GitHub repository is mapped to a branch?
  - id: createGithubRepository
    intent: Map a GitHub repo to a branch
    question: How do I map a new GitHub repository to a branch?
  - id: updateGithubRepository
    intent: Update the GitHub repo mapped to a branch
    question: Can I change which GitHub repository a branch maps to?
  - id: deleteGithubRepository
    intent: Unmap the GitHub repo from a branch
    question: Can I remove the GitHub repository mapping from a branch?
  phrasing_ops: 7
  slug: xata-github-app-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for retrieving log entries for a branch
  name: Xata Logs API
  phrasing_intents:
  - id: branchLogs
    intent: Get logs for a branch
    question: How do I see the logs for a branch between two timestamps?
  phrasing_ops: 1
  slug: xata-logs-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for linking user accounts to cloud marketplace subscriptions
  name: Xata Marketplace API
  phrasing_intents:
  - id: registerMarketplace
    intent: Register a user with a cloud marketplace
    question: How do I link my account to a cloud marketplace subscription?
  phrasing_ops: 1
  slug: xata-marketplace-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for retrieving observability metrics for a branch
  name: Xata Metrics API
  phrasing_intents:
  - id: branchMetrics
    intent: Get time-series metrics for a branch
    question: How many requests did a particular branch handle over a time period?
  phrasing_ops: 1
  slug: xata-metrics-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting organizations
  name: Xata Organizations API
  phrasing_intents:
  - id: getOrganizationsList
    intent: List organizations I belong to
    question: Which organizations does my account have access to?
  - id: createOrganization
    intent: Create a new organization
    question: How do I create a new organization with myself as the only owner?
  - id: getOrganization
    intent: Get an organization's details
    question: What information is stored for a specific organization?
  - id: updateOrganization
    intent: Rename an organization
    question: Can I rename an organization I own?
  - id: deleteOrganization
    intent: Delete an organization
    question: Can I permanently delete an organization?
  - id: listOrganizationMembers
    intent: List members of an organization
    question: Who are the members of a given organization?
  - id: removeOrganizationMember
    intent: Remove a member from an organization
    question: How do I kick a user out of an organization?
  - id: listOrganizationInvitations
    intent: List pending organization invitations
    question: Which invitations to join my organization are still open?
  phrasing_ops: 14
  slug: xata-organizations-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: Operations for creating, retrieving, updating, and deleting projects within an organization
  name: Xata Projects API
  phrasing_intents:
  - id: listRegions
    intent: List regions where branches can be deployed
    question: Which regions can I deploy new branches into for my organization?
  - id: listInstanceTypes
    intent: List instance types for a region
    question: What instance types can I choose from in a given region?
  - id: listImages
    intent: List images for a region
    question: What base images are available in a region?
  - id: listExtensions
    intent: List extensions for an image
    question: What extensions are available for a given image?
  - id: getOrganizationLimits
    intent: Get organization resource limits
    question: What are my organization's limits on projects and branches?
  - id: getDefaultProjectLimits
    intent: Get default project limits
    question: What are the default limits for new projects in my organization?
  - id: listProjects
    intent: List projects in an organization
    question: Which projects does my organization have?
  - id: createProject
    intent: Create a project
    question: How do I create a new project in my organization?
  phrasing_ops: 14
  slug: xata-projects-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: The Projects Webhooks API from Xata — 1 operation(s) for projects webhooks.
  name: Xata Projects Webhooks API
  phrasing_intents:
  - id: githubWebhook
    intent: Receive GitHub App events
    question: How does GitHub send App events to my Xata project?
  phrasing_ops: 1
  slug: xata-projects-webhooks-api
- baseURL: https://api.xata.tech
  baseurl_source: declared
  description: The Webhooks API from Xata — 2 operation(s) for webhooks.
  name: Xata Webhooks API
  phrasing_intents:
  - id: orbWebhook
    intent: Receive Orb billing webhook events
    question: How does Orb send billing events to my Xata database?
  - id: stripeWebhook
    intent: Receive Stripe webhook events
    question: How does Stripe send payment events to my Xata database?
  phrasing_ops: 2
  slug: xata-webhooks-api
artifact_total: 51
collections:
- collection_type: open
  name: Xata API Keys API
  slug: open-xata-api-keys-api
- collection_type: open
  name: Xata API Keys Billing API
  slug: open-xata-billing-api
- collection_type: open
  name: Xata API Keys Branches API
  slug: open-xata-branches-api
- collection_type: open
  name: Xata API Keys Gateway API
  slug: open-xata-gateway-api
- collection_type: open
  name: Xata API Keys GitHub App API
  slug: open-xata-github-app-api
- collection_type: open
  name: Xata API Keys Logs API
  slug: open-xata-logs-api
- collection_type: open
  name: Xata API Keys Marketplace API
  slug: open-xata-marketplace-api
- collection_type: open
  name: Xata API Keys Metrics API
  slug: open-xata-metrics-api
- collection_type: open
  name: Xata API Keys Organizations API
  slug: open-xata-organizations-api
- collection_type: open
  name: Xata API Keys Projects API
  slug: open-xata-projects-api
- collection_type: open
  name: Xata API Keys Projects Webhooks API
  slug: open-xata-projects-webhooks-api
- collection_type: open
  name: Xata API Keys Webhooks API
  slug: open-xata-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/xata/overview
- group: other
  href: https://artifacts.apis.io/xata/capabilities/xata-capability-edges.yml
  title: Xata Business Capability Map
  type: CapabilityMap
  url: capabilities/xata-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xata/agentic-access/xata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xata-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xata/security/xata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/xata-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/xata/security/xata-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xata-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/xata/security/xata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xata-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xata/authentication/xata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xata/scopes/xata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/xata-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://xata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://xata.io/docs/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xataio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xataio
- group: other
  title: ''
  type: X
  url: https://twitter.com/xata
- group: company
  title: ''
  type: Blog
  url: https://xata.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://xata.io/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://www.xatastatus.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.xata.tech/openapi.json
- group: commercial
  href: https://artifacts.apis.io/xata/plans/xata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xata-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xata/rate-limits/xata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xata-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xata/finops/xata-finops.yml
  title: ''
  type: FinOps
  url: finops/xata-finops.yml
- group: other
  href: https://artifacts.apis.io/xata/compliance/xata-compliance.yml
  title: ''
  type: Attestations
  url: compliance/xata-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xataio/nextjs-claude-code-starter
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xataio/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://xata.io/.well-known/agent-skills/index.json
created: '2026-06-12'
description: Xata is a serverless Postgres platform designed for modern development and agentic workloads, offering instant database branching with copy-on-write storage so teams can clone any Postgres database in under one second. The platform provides a managed REST API, CLI, TypeScript and Python SDKs, and a WebSocket wire-protocol proxy for direct Postgres connections. Xata supports schema migrations, built-in PII anonymization, and scale-to-zero compute, with deployment options spanning Xata Cloud (SaaS), BYOC, and open-source self-hosted. An open-source AI agent (Xata Agent) monitors and optimizes PostgreSQL performance with MCP server extensibility.
examples:
- key_count: 7
  name: Xata Branch Credentials Example
  slug: xata-branch-credentials-example
- key_count: 4
  name: Xata Create Branch Example
  slug: xata-create-branch-example
- key_count: 2
  name: Xata Create Organization Example
  slug: xata-create-organization-example
- key_count: 6
  name: Xata Organization Response Example
  slug: xata-organization-response-example
- key_count: 1
  name: Xata Sql Query Example
  slug: xata-sql-query-example
- key_count: 1
  name: Xata Sql Response Example
  slug: xata-sql-response-example
finops:
- has_sources: true
  method: generated
  name: Xata Finops
  primary_unit: ''
  service_category: Database
  slug: xata-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xata.png
json_schemas:
- name: APIKeyPreview
  property_count: 11
  slug: xata-apikeypreview
- name: BillingInvoice
  property_count: 7
  slug: xata-billinginvoice
- name: BranchCredentials
  property_count: 2
  slug: xata-branchcredentials
- name: BranchMetadata
  property_count: 14
  slug: xata-branchmetadata
- name: ErrorResponse
  property_count: 17
  slug: xata-errorresponse
- name: Organization
  property_count: 4
  slug: xata-organization
- name: Project
  property_count: 5
  slug: xata-project
- name: QueryResult
  property_count: 5
  slug: xata-queryresult
- name: SQLRequest
  property_count: 4
  slug: xata-sqlrequest
- name: User
  property_count: 2
  slug: xata-user
jsonld:
- class_count: 65
  name: Xata Context
  property_count: 0
  slug: xata-context
layout: provider
modified: '2026-06-12'
name: Xata
nav: Providers
network: true
overview: 'Xata publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including API Keys API, Billing API, Branches API, and 9 more. Tagged areas include Database, PostgreSQL, Serverless, Developer Tools, and Branching.


  The Xata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Xata''s developer surface includes authentication, documentation, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Xata Plans Pricing
  plan_count: 4
  slug: xata-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: Xata Rate Limits
  slug: xata-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Xata — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: xata-jsonschema-spectral-rules
scopes:
- name: Xata Scopes
  scope_count: 15
  slug: xata-scopes
  summary_line: 15 scopes · implicit
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.51
      facet: regulatory
      mean: 15.1
      score: 38.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.73
  coverage:
    artifact_dirs: 25
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 58.2
    developer_ergonomics: 30.7
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 41.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xata/xata-2026-06-20T201708.png
security:
- kind: authentication
  name: Xata Authentication
  slug: xata-authentication
  summary_line: apiKey/oauth2/openIdConnect · 4 schemes
- kind: domain-security
  name: Xata Domain Security
  slug: xata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Xata Vulnerability Disclosure
  slug: xata-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Xata Trust Center
  slug: xata-trust-center
  summary_line: HIPAA, GDPR
slug: xata
tags:
- Database
- PostgreSQL
- Serverless
- Developer Tools
- Branching
- AI Agents
website: https://xata.io/
---
