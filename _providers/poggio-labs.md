---
access_model:
  confidence: high
  label: Free 14-day trial, then $49/user/month
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - https://poggio.io/pricing
  - plans/poggio-labs-plans-pricing.yml
  - authentication
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 56.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 2
  name: Poggio Labs Agentic Access
  operation_count: 36
  slug: poggio-labs-agentic-access
  summary_line: 36 operations · 21 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Versioned REST API (v2) exposing Poggio account intelligence, context search, account digests, the superagent chat, Salesforce account-plan writeback, and third-party integration registration. Secured
  name: Poggio REST API v2
  slug: poggio-rest-api-v2
- description: Hosted, remote Model Context Protocol server exposing Poggio account intelligence to AI clients — search and fetch account intelligence documents, create or recreate accounts, and query the Poggio ass
  name: Poggio MCP Server
  slug: poggio-mcp-server
- description: 'Stateless Streamable HTTP MCP service shipped with Goalkeeper, exposing 11 tools for creating and reading goals, appending status/health/evaluation reports, and managing labels. Supports MCP protocol '
  name: Goalkeeper MCP Server
  slug: goalkeeper-mcp-server
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Scoped credentials owned by an organization and user.
  name: Poggio Labs API Tokens API
  phrasing_intents:
  - id: listApiTokens
    intent: List my API tokens
    question: Which API tokens have I created in my active organization?
  - id: createApiToken
    intent: Create an API token
    question: How do I generate a new API token with specific scopes?
  - id: listApiTokenScopes
    intent: List API token scopes
    question: What scopes can I assign to an API token?
  - id: revokeApiToken
    intent: Revoke an API token
    question: How do I immediately revoke an API token I no longer need?
  phrasing_ops: 4
  slug: poggio-labs-api-tokens-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: User session lifecycle.
  name: Poggio Labs Authentication API
  phrasing_intents:
  - id: getAuthSession
    intent: Get the current session
    question: Who am I logged in as right now?
  - id: getAuthConfiguration
    intent: Get the configured login method
    question: Which login method is configured for this service?
  - id: beginAuthLogin
    intent: Start the login flow
    question: How do I start the login process?
  - id: loginWithEmail
    intent: Sign in with email and password
    question: How do I sign in with my email and password?
  - id: registerWithEmail
    intent: Register an email user
    question: How do I register a new user with an email?
  - id: verifyEmail
    intent: Verify an email with a token
    question: How do I confirm an email address with the verification token?
  - id: completeAuthLogin
    intent: Complete the login callback
    question: After the login flow, where does the user's browser go?
  - id: logoutAuthSession
    intent: Log out of the current session
    question: How do I end my current session?
  phrasing_ops: 8
  slug: poggio-labs-authentication-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Organization goals and their label taxonomy.
  name: Poggio Labs Goals API
  phrasing_intents:
  - id: listGoals
    intent: List goals
    question: Which goals exist in my organization?
  - id: createGoal
    intent: Publish a goal
    question: How do I publish a new goal with a timeframe?
  - id: getGoal
    intent: Get a goal
    question: What are the details of a goal?
  - id: updateGoal
    intent: Update goal metadata
    question: Can I rename a goal or change its timeframe?
  - id: deleteGoal
    intent: Delete a goal
    question: How do I permanently delete a goal?
  - id: listGoalUpdates
    intent: List a goal's status history
    question: What status updates have been recorded for a goal?
  - id: createGoalUpdate
    intent: Report a goal's status update
    question: How do I report that a goal is on track or off track?
  - id: listGoalLabels
    intent: List goal labels
    question: What labels are available for tagging goals?
  phrasing_ops: 12
  slug: poggio-labs-goals-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Organization membership and active organization selection.
  name: Poggio Labs Organizations API
  phrasing_intents:
  - id: listOrganizations
    intent: List my organizations and active one
    question: Which organizations do I belong to, and which one is active?
  - id: createOrganization
    intent: Create an organization
    question: How do I create a new organization under my account?
  - id: switchOrganization
    intent: Switch to another organization
    question: How do I switch my active organization to one I'm a member of?
  - id: updateCurrentOrganization
    intent: Rename my active organization
    question: How do I rename the organization I'm currently active in?
  - id: listCurrentOrganizationMembers
    intent: List members of my active organization
    question: Who are the members of the organization I'm active in?
  - id: updateCurrentOrganizationMemberRole
    intent: Change a member's role in my org
    question: How do I promote or demote someone in my organization?
  - id: listCurrentOrganizationInvitations
    intent: List pending invitations to my org
    question: Which invitations are still pending for the organization I'm active in?
  - id: createCurrentOrganizationInvitation
    intent: Invite someone to my organization
    question: How do I invite a teammate to the organization I'm active in?
  phrasing_ops: 11
  slug: poggio-labs-organizations-api
- baseURL: https://api.poggio.io/v2
  baseurl_source: declared
  description: Service status endpoints.
  name: Poggio Labs System API
  phrasing_intents:
  - id: getApiHealth
    intent: Check the REST API health
    question: Is the Goalkeeper REST API up and responding?
  phrasing_ops: 1
  slug: poggio-labs-system-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/poggio-labs/capabilities/poggio-labs-capability-edges.yml
  title: Poggio Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/poggio-labs-capability-edges.yml
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/poggiolabs/goalkeeper/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/poggio-labs/agentic-access/poggio-labs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poggio-labs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/security/poggio-labs-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poggio-labs-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://poggio.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://poggio.io/docs
- group: docs
  title: ''
  type: Documentation
  url: https://poggio.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://poggio.io/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://poggio.io/docs
- group: company
  title: ''
  type: Blog
  url: https://poggio.io/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://poggio.io/pricing
- group: start
  title: ''
  type: Login
  url: https://poggio.io/app/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://poggio.io/app/sign-up
- group: operate
  title: ''
  type: Support
  url: mailto:hello@poggio.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poggio.io/docs/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poggio.io/docs/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.poggio.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.poggio.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/poggiolabs
- group: agent
  href: https://artifacts.apis.io/poggio-labs/mcp/poggio-labs-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poggio-labs-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poggio-labs/llms/poggio-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poggio-labs-llms.txt
- group: agent
  href: https://artifacts.apis.io/poggio-labs/well-known/poggio-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poggio-labs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/authentication/poggio-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poggio-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/conventions/poggio-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poggio-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/lifecycle/poggio-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poggio-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/conformance/poggio-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poggio-labs-conformance.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/security/poggio-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poggio-labs-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/poggio-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/plans/poggio-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poggio-labs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/poggio-labs/rate-limits/poggio-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poggio-labs-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/poggio-labs/packages/poggio-labs-packages.yml
  title: ''
  type: Packages
  url: packages/poggio-labs-packages.yml
- group: docs
  href: https://artifacts.apis.io/poggio-labs/openapi/_original/poggio-labs-goalkeeper-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/poggio-labs-goalkeeper-openapi.json
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/poggiolabs/goalkeeper
- group: design
  href: https://artifacts.apis.io/poggio-labs/conventions/poggio-labs-goalkeeper-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/poggio-labs-goalkeeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/errors/poggio-labs-goalkeeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poggio-labs-goalkeeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/poggio-labs/data-model/poggio-labs-goalkeeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poggio-labs-goalkeeper-data-model.yml
- group: operate
  href: https://artifacts.apis.io/poggio-labs/changelog/poggio-labs-goalkeeper-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poggio-labs-goalkeeper-changelog.yml
- group: auth
  href: https://artifacts.apis.io/poggio-labs/scopes/poggio-labs-goalkeeper-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/poggio-labs-goalkeeper-scopes.yml
- group: build
  href: https://artifacts.apis.io/poggio-labs/mcp/poggio-labs-goalkeeper-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/poggio-labs-goalkeeper-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/overlays/poggio-labs-goalkeeper-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/poggio-labs-goalkeeper-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/terms/poggio-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/poggio-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/privacy/poggio-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/poggio-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/poggio-labs/eligibility/poggio-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/poggio-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/poggio-labs/ai-preferences/poggio-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/poggio-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/poggio-labs/data-license/poggio-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/poggio-labs-data-license.yml
created: '2026-07-17'
description: Poggio (Poggio Labs) is an AI revenue intelligence platform for enterprise sales teams — a "Revenue Superagent" that unlocks Salesforce investment by combining deep-research AI agents with a unified context engine connecting CRM, call recordings (Gong), documents, and real-time web intelligence to arm sellers with always-current account knowledge, prioritization, relationship maps, and automated account plans. Poggio exposes its intelligence programmatically through a versioned REST API (v2) and a hosted Model Context Protocol (MCP) server, both secured with OAuth 2.0 (authorization code, client credentials, refresh token) and dynamic client registration, plus native Slack, Salesforce/Agentforce, Highspot, and Gong integrations. Poggio Labs also ships Goalkeeper, an Apache-2.0 self-hosted "durable goals" service for teams of people and AI agents, with its own OpenAPI 3.1 REST API and a stateless Streamable HTTP MCP server distributed as container images. Backed by Accel.
finops:
- has_sources: true
  method: derived
  name: Poggio Labs Finops
  primary_unit: user
  service_category: ''
  slug: poggio-labs-finops
  template: false
image: https://poggio.io/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.poggio.io over HTTP requiring OAuth; 5 tools listed.
  name: Poggio Labs MCP Server
  slug: poggio
modified: '2026-09-16'
name: Poggio Labs
nav: Providers
network: true
overview: 'Poggio Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including API Tokens API, Authentication API, Goals API, and 5 more. Tagged areas include Company, Artificial Intelligence, Revenue Intelligence, Sales, and Account Intelligence.


  The Poggio Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Poggio Labs'' developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 38 more developer resources.'
plans:
- name: Poggio Labs Plans Pricing
  plan_count: 3
  slug: poggio-labs-plans-pricing
- name: Poggio Labs Price Estimates
  plan_count: 0
  slug: poggio-labs-price-estimates
random_paper: 28
rate_limits:
- limit_count: 0
  name: Poggio Labs Rate Limits
  slug: poggio-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Poggio Labs API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 9
    warn: 6
  slug: poggio-labs-rules
scopes:
- name: Poggio Labs Goalkeeper Scopes
  scope_count: 6
  slug: poggio-labs-goalkeeper-scopes
  summary_line: 6 scopes
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.02
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 50.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 48.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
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
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/poggio-labs/poggio-labs-2026-08-17T081318.png
security:
- kind: authentication
  name: Poggio Labs Authentication
  slug: poggio-labs-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Poggio Labs Domain Security
  slug: poggio-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Poggio Labs Trust Center
  slug: poggio-labs-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Research a company account with Poggio
  slug: poggio-labs-account-intelligence
  url: https://artifacts.apis.io/poggio-labs/skills/poggio-labs-account-intelligence.md
- name: Track a durable goal with Goalkeeper
  slug: poggio-labs-goalkeeper-durable-goals
  url: https://artifacts.apis.io/poggio-labs/skills/poggio-labs-goalkeeper-durable-goals.md
- name: Write a Salesforce account plan with Poggio
  slug: poggio-labs-salesforce-account-plan
  url: https://artifacts.apis.io/poggio-labs/skills/poggio-labs-salesforce-account-plan.md
slug: poggio-labs
tags:
- Company
- Artificial Intelligence
- Revenue Intelligence
- Sales
- Account Intelligence
- CRM
- Salesforce
- MCP
- AI Agents
- Enterprise
- Open Source
- Goals
- Gong
- Slack
- Revenue
- Automation
website: https://poggio.io/
---
