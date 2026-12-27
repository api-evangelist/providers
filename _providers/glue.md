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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 44.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public GraphQL API for the Glue workspace — send messages (sendMessage), read workspaces, threads, and groups, with Relay cursor-connection pagination and OAuth2 bearer auth.
  name: Glue GraphQL API
  slug: glue-graphql-api
artifact_total: 11
asyncapis:
- description: Faithful AsyncAPI rendering of Glue's documented outbound webhook catalog. Webhooks are configured per OAuth Application; when a workspace authorizes the app, Glue creates a webhook posting to the app
  name: Glue Outbound Webhooks
  slug: glue-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/glue/plans/glue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glue-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/glue/security/glue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glue.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.glue.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glue.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.glue.ai/developers/graphql-api/getting_started.md
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.glue.ai/developers/graphql-api/getting_started.md
- group: company
  title: ''
  type: Blog
  url: https://glue.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://glue.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.glue.ai/auth?intent=signup
- group: start
  title: ''
  type: Login
  url: https://app.glue.ai/auth?intent=signin
- group: operate
  title: ''
  type: Support
  url: https://docs.glue.ai/get-started/help-and-support.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glue.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glue.ai/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.glue.ai
- group: auth
  title: ''
  type: Compliance
  url: https://glue.ai/company/security
- group: auth
  href: https://artifacts.apis.io/glue/authentication/glue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glue-authentication.yml
- group: auth
  href: https://artifacts.apis.io/glue/scopes/glue-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/glue-scopes.yml
- group: agent
  href: https://artifacts.apis.io/glue/mcp/glue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glue-mcp.yml
- group: agent
  href: https://artifacts.apis.io/glue/well-known/glue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glue-well-known.yml
- group: docs
  href: https://artifacts.apis.io/glue/asyncapi/glue-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/glue-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/glue/asyncapi/glue-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/glue-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/glue/conventions/glue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glue-conventions.yml
- group: design
  href: https://artifacts.apis.io/glue/conventions/glue-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/glue-conventions.yml
- group: design
  href: https://artifacts.apis.io/glue/conformance/glue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glue-conformance.yml
- group: design
  href: https://artifacts.apis.io/glue/lifecycle/glue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glue-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/glue/llms/glue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glue-llms.txt
- group: agent
  href: https://artifacts.apis.io/glue/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/apiglue/talks/blob/3b4fb169d32eac883f17ae215a73995488750eb4/api-design/rulesets/api-design-standards-ruleset-extended.json
- group: commercial
  href: https://artifacts.apis.io/glue/terms/glue-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glue-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glue/privacy/glue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glue-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glue/compliance/glue-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glue-compliance.yml
- group: other
  href: https://artifacts.apis.io/glue/eligibility/glue-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glue-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glue/ai-preferences/glue-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glue-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glue/data-license/glue-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glue-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/apiglue/claude-marketplace-api-governance
created: '2026-07-17'
description: Glue is a team communication platform that replaces channel-based chat with structured, named threads so decisions stay organized and don't get lost, with AI agents (@Glue, @Cursor) that can be mentioned inside threads to summarize, add context, and generate work. For developers, Glue exposes a public GraphQL API at api.gluegroups.com for sending messages and reading workspaces, threads, and groups; OAuth 2.0 authentication (client-credentials for the GraphQL API, plus an authorization-code flow with dynamic client registration and PKCE for a hosted remote MCP server at mcp.glue.ai); outbound webhooks (message.created, thread.created) signed with HMAC-SHA256; and idempotent upsert keys on message and thread creation. Glue is SOC 2 compliant, supports SSO (Google, Okta), and is backed by Craft Ventures and Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Glue Finops
  primary_unit: user
  service_category: ''
  slug: glue-finops
  template: false
image: https://glue.ai/images/opengraph.jpg
layout: provider
mcp_servers:
- description: Glue's hosted remote MCP server for its team-communication workspace. The /mcp endpoint on api.glue.ai returns HTTP 401 with a WWW-Authenticate challenge whose resource_metadata points at https://mcp.
  name: Glue MCP Server
  slug: glue
modified: '2026-07-19'
name: Glue
nav: Providers
network: true
overview: 'Glue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Team Communication, Messaging, and Collaboration.


  The Glue catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Glue''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 29 more developer resources.'
plans:
- name: Glue Plans Pricing
  plan_count: 3
  slug: glue-plans-pricing
- name: Glue Price Estimates
  plan_count: 0
  slug: glue-price-estimates
random_paper: 29
rules:
- authorship: provider
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Glue — talks rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 1
    info: 0
    warn: 0
  slug: glue-talks-spectral-rules
scopes:
- name: Glue Scopes
  scope_count: 6
  slug: glue-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 59.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.79
      facet: regulatory
      mean: 15.1
      score: 33.7
      weight: 0.15
    base: 56.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.2
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.0
    catalog_earned_first_party: 27.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 63.6
    contract_quality: 39.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 59.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glue/glue-2026-07-25T215936.png
security:
- kind: authentication
  name: Glue Authentication
  slug: glue-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Glue Domain Security
  slug: glue-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Post a message to a Glue thread
  slug: glue-post-message
  url: https://artifacts.apis.io/glue/skills/glue-post-message.md
slug: glue
tags:
- Company
- Software-as-a-Service
- Team Communication
- Messaging
- Collaboration
- GraphQL
- Webhook
- MCP
- Productivity
- AI Agents
website: https://glue.ai
---
