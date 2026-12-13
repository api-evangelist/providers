---
access_model:
  confidence: high
  label: Subscription · Sales-gated · Credentials issued by email
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.sendoso.com/compare-plans
  - https://developer.sendoso.com/rest-api/overview/authentication
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-12'
api_count: 8
apis:
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: Browse the Sendoso marketplace catalog, get AI-selected gift recommendations for a recipient, and send either. Four operations on /api/v3, scoped to `marketplace` and `smartsend`.
  name: Sendoso Marketplace and SmartSend API
  phrasing_intents:
  - id: getMarketplaceProducts
    intent: Browse the marketplace catalog
    question: What products are in the marketplace catalog?
  - id: sendMarketplaceProduct
    intent: Send a marketplace product to a recipient
    question: How do I send a product from the marketplace catalog to a customer?
  phrasing_ops: 2
  slug: sendoso-marketplace-api
- baseURL: https://developer.sendoso.com/webhooks/introduction
  baseurl_source: declared
  description: Twenty-eight Svix-signed send lifecycle events delivered to an endpoint you control. Subscriptions are configured in a hosted portal; there is no webhook management API.
  name: Sendoso Webhooks
  slug: sendoso-webhooks
- description: OAuth-protected remote MCP server over the Sendoso platform, at https://app.sendoso.com/mcp. Publishes RFC 9728 protected-resource and RFC 8414 authorization-server metadata with dynamic client regist
  name: Sendoso MCP Server
  slug: sendoso-mcp
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: Campaigns, called "touches" in the API.
  name: Sendoso Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List active campaigns
    question: Which active campaigns are set up in my organization?
  - id: getCampaign
    intent: Get a campaign
    question: What are the details of a specific campaign?
  phrasing_ops: 2
  slug: sendoso-campaigns-api
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: Create and retrieve gift, direct mail and eGift sends.
  name: Sendoso Sends API
  phrasing_intents:
  - id: getSends
    intent: List all sends in the org
    question: Who has sent gifts across the whole company?
  - id: createSend
    intent: Send a gift or eGift
    question: How do I send a physical gift to a contact's address?
  - id: generateEgiftLinks
    intent: Generate eGift links for my forms
    question: How do I get a unique eGift link for each recipient to embed in my own email?
  phrasing_ops: 3
  slug: sendoso-sends-api
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: AI-selected gift recommendations and sending them.
  name: Sendoso Smart Send API
  phrasing_intents:
  - id: getGiftRecommendations
    intent: Get gift recommendations for a recipient
    question: What gifts would be a good fit for a recipient I'm emailing?
  - id: sendRecommendation
    intent: Send a recommended gift to a recipient
    question: Can I automatically pick and ship a gift to a recipient?
  phrasing_ops: 2
  slug: sendoso-smartsend-api
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: Team groups and their members.
  name: Sendoso Teams API
  phrasing_intents:
  - id: getTeamGroups
    intent: List team groups
    question: Which team groups exist in my organization?
  - id: getTeamGroupUsers
    intent: List users in a team group
    question: Who are the members of a particular team group?
  phrasing_ops: 2
  slug: sendoso-teams-api
- baseURL: https://app.sendoso.com/api/v3
  baseurl_source: declared
  description: Read the authorized user, list organization users, invite new users.
  name: Sendoso Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the current user
    question: Who am I logged in as?
  - id: getUsers
    intent: List active users in the org
    question: Which users are active in my organization?
  - id: inviteUser
    intent: Invite a new user to a team
    question: How do I invite a new person to a team?
  - id: scimGetUsers
    intent: List users via SCIM
    question: Can I list all users using SCIM?
  - id: scimCreateUser
    intent: Create a user via SCIM
    question: How do I create a user through SCIM?
  - id: scimUpdateUser
    intent: Update a SCIM user
    question: Can I change a user's role or team through SCIM?
  phrasing_ops: 6
  slug: sendoso-users-api
artifact_total: 21
asyncapis:
- description: Sendoso webhooks deliver real-time send status updates. Sendoso does not publish an AsyncAPI document; this description was generated by API Evangelist from Sendoso's own webhook documentation at http
  name: Sendoso Webhooks
  slug: sendoso-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/sendoso/capabilities/sendoso-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/sendoso-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/sendoso/overlays/sendoso-core-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendoso-core-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sendoso/overlays/sendoso-scim-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sendoso-scim-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.sendoso.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.sendoso.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.sendoso.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sendoso.com/rest-api/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.sendoso.com/rest-api/reference/sends/get-sends
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.sendoso.com/rest-api/overview/introduction
- group: auth
  href: https://artifacts.apis.io/sendoso/authentication/sendoso-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sendoso-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sendoso/scopes/sendoso-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sendoso-scopes.yml
- group: design
  href: https://artifacts.apis.io/sendoso/conventions/sendoso-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sendoso-conventions.yml
- group: design
  href: https://artifacts.apis.io/sendoso/conventions/sendoso-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sendoso-conventions.yml
- group: operate
  href: https://artifacts.apis.io/sendoso/rate-limits/sendoso-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sendoso-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sendoso/errors/sendoso-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sendoso-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sendoso/lifecycle/sendoso-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sendoso-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sendoso/conformance/sendoso-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sendoso-conformance.yml
- group: design
  href: https://artifacts.apis.io/sendoso/data-model/sendoso-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sendoso-data-model.yml
- group: start
  href: https://artifacts.apis.io/sendoso/sandbox/sendoso-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sendoso-sandbox.yml
- group: design
  href: https://artifacts.apis.io/sendoso/components/sendoso-components.yml
  title: ''
  type: Components
  url: components/sendoso-components.yml
- group: commercial
  href: https://artifacts.apis.io/sendoso/plans/sendoso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sendoso-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/sendoso/packages/sendoso-packages.yml
  title: ''
  type: Packages
  url: packages/sendoso-packages.yml
- group: agent
  href: https://artifacts.apis.io/sendoso/well-known/sendoso-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sendoso-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sendoso/mcp/sendoso-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sendoso-mcp.yml
- group: build
  href: https://artifacts.apis.io/sendoso/mcp/sendoso-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sendoso-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/sendoso/a2a/sendoso-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sendoso-a2a.yml
- group: agent
  href: https://artifacts.apis.io/sendoso/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sendoso/llms/sendoso-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sendoso-llms.txt
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.sendoso.com/llms.txt
- group: docs
  href: https://artifacts.apis.io/sendoso/asyncapi/sendoso-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sendoso-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sendoso/asyncapi/sendoso-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/sendoso-webhooks-asyncapi.yml
- group: auth
  href: https://artifacts.apis.io/sendoso/security/sendoso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sendoso-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sendoso/security/sendoso-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sendoso-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sendoso/security/sendoso-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sendoso-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sendoso/rules/sendoso-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sendoso-rules.yml
- group: design
  href: https://artifacts.apis.io/sendoso/vocabulary/sendoso-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sendoso-vocabulary.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.sendoso.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: mailto:developers@sendoso.com
- group: company
  title: ''
  type: Blog
  url: https://www.sendoso.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sendoso.com/compare-plans
- group: start
  title: ''
  type: Login
  url: https://app.sendoso.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sendoso.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sendoso.com/privacy
- group: auth
  title: ''
  type: SecurityCenter
  url: https://security.sendoso.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sendoso
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sendoso
- group: commercial
  href: https://artifacts.apis.io/sendoso/terms/sendoso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sendoso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sendoso/compliance/sendoso-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sendoso-compliance.yml
- group: other
  href: https://artifacts.apis.io/sendoso/eligibility/sendoso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sendoso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sendoso/ai-preferences/sendoso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sendoso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sendoso/data-license/sendoso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sendoso-data-license.yml
created: '2026-05-02'
description: Sendoso is a corporate gifting and direct mail platform that lets sales, marketing, customer success and people teams send physical gifts, branded swag, eGifts, direct mail and charitable donations at scale. The Sendoso Core API (v3) automates sending against pre-configured campaigns — physical gifts to a known address, physical gifts with recipient address collection, and eGifts delivered by email or as embeddable links — while the Marketplace and SmartSend APIs send from an open catalog and let Sendoso pick the gift from the recipient's interests. A SCIM 2.0 surface handles user provisioning, an embeddable iFrame puts the whole send flow inside a partner application, and Svix-signed webhooks report twenty-eight send lifecycle events. Sendoso also ships an OAuth-protected MCP server, an agent skill and an A2A agent card, and integrates with Salesforce, HubSpot, Outreach, SalesLoft, Marketo and other CRM and sales engagement tools.
finops:
- has_sources: true
  method: derived
  name: Sendoso Finops
  primary_unit: ''
  service_category: ''
  slug: sendoso-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sendoso.png
layout: provider
mcp_servers:
- description: Sendoso ships TWO remote MCP servers, and they are different products. The production server at https://app.sendoso.com/mcp is an OAuth-protected agent surface over the Sendoso platform itself — it an
  name: Sendoso MCP Server
  slug: sendoso-mcp-yml
modified: '2026-08-13'
name: Sendoso
nav: Providers
network: true
overview: 'Sendoso is listed with 8 APIs on the [APIs.io](https://apis.io/) network, including Marketplace and SmartSend API, Webhooks, Campaigns API, and 5 more. Tagged areas include Corporate Gifting, Direct Mail, Sales Engagement, Marketing Automation, and CRM Integration.


  The Sendoso catalog on APIs.io includes 1 event-driven AsyncAPI specification and 2 Spectral governance rulesets.


  Sendoso''s developer surface includes developer portal, documentation, API reference, getting-started guide, authentication, sandbox, support, and 44 more developer resources.'
plans:
- name: Sendoso Plans Pricing
  plan_count: 5
  slug: sendoso-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Sendoso Rate Limits
  slug: sendoso-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sendoso — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sendoso-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sendoso API Rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 2
  slug: sendoso-rules
scopes:
- name: Sendoso Scopes
  scope_count: 6
  slug: sendoso-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.5
      facet: regulatory
      mean: 15.1
      score: 45.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 20.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.3
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 33.0
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 58.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sendoso/sendoso-2026-06-20T193656.png
security:
- kind: authentication
  name: Sendoso Authentication
  slug: sendoso-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Sendoso Domain Security
  slug: sendoso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sendoso Vulnerability Disclosure
  slug: sendoso-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Sendoso Trust Center
  slug: sendoso-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: Sendoso
  slug: sendoso-skill
slug: sendoso
tags:
- Corporate Gifting
- Direct Mail
- Sales Engagement
- Marketing Automation
- CRM Integration
- E Gifts
- Swag and Merchandise
- Fulfillment
- Employee Recognition
- Account Based Marketing
- SCIM Provisioning
- Webhook
- A2A
website: https://www.sendoso.com/
---
