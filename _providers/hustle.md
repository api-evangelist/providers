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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Hustle Agentic Access
  operation_count: 23
  slug: hustle-agentic-access
  summary_line: 23 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Access Token API from Hustle — 1 operation(s) for access token.
  name: Hustle Access Token API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token for the API
    question: How does my backend get an access token to read and write Hustle resources?
  phrasing_ops: 1
  slug: hustle-access-token-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Agents API from Hustle — 2 operation(s) for agents.
  name: Hustle Agents API
  phrasing_intents:
  - id: getAgents
    intent: List agents
    question: Which agents are in my Hustle account?
  - id: postAgents
    intent: Invite an agent
    question: How do I invite a new agent to Hustle?
  - id: putAgentsById
    intent: Update an agent
    question: Can I change an existing agent's name?
  phrasing_ops: 3
  slug: hustle-agents-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Custom Fields API from Hustle — 1 operation(s) for custom fields.
  name: Hustle Custom Fields API
  phrasing_intents:
  - id: getCustomFields
    intent: List custom fields
    question: What custom fields exist in my account?
  - id: postCustomFields
    intent: Create a custom field
    question: How do I add a custom field to an organization?
  phrasing_ops: 2
  slug: hustle-custom-fields-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Groups API from Hustle — 1 operation(s) for groups.
  name: Hustle Groups API
  phrasing_intents:
  - id: getGroups
    intent: List groups
    question: Which groups exist in my organization?
  - id: postGroups
    intent: Create a group
    question: How do I create a new group for my organization?
  phrasing_ops: 2
  slug: hustle-groups-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Integrations API from Hustle — 1 operation(s) for integrations.
  name: Hustle Integrations API
  phrasing_intents:
  - id: patchIntegrations
    intent: Update an integration
    question: Can I change the settings of an existing integration?
  - id: postIntegrations
    intent: Create an integration
    question: How do I connect a new integration to Hustle?
  - id: getIntegrations
    intent: List integrations
    question: Which integrations are connected to my organization?
  phrasing_ops: 3
  slug: hustle-integrations-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Leads API from Hustle — 1 operation(s) for leads.
  name: Hustle Leads API
  phrasing_intents:
  - id: getLeads
    intent: Find a lead by phone number
    question: How do I look up a lead by phone number?
  - id: patchLeads
    intent: Update leads with a JSON patch
    question: How do I apply a JSON patch to a lead?
  - id: postLeads
    intent: Create or update a lead
    question: How do I add a new lead to my organization?
  phrasing_ops: 3
  slug: hustle-leads-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Messages API from Hustle — 1 operation(s) for message delivery status.
  name: Hustle Messages API
  phrasing_intents:
  - id: getMessagesById
    intent: Check a message's delivery status
    question: Has my message been delivered yet?
  phrasing_ops: 1
  slug: hustle-messages-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Organizations API from Hustle — 1 operation(s) for organizations.
  name: Hustle Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations in my Hustle account
    question: Which organizations are in my Hustle account?
  phrasing_ops: 1
  slug: hustle-organizations-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Tags API from Hustle — 1 operation(s) for tags.
  name: Hustle Tags API
  phrasing_intents:
  - id: getTags
    intent: List tags
    question: What tags exist in my Hustle account?
  - id: postTags
    intent: Create a tag
    question: How do I create a new tag for my organization?
  phrasing_ops: 2
  slug: hustle-tags-api
- baseURL: https://api.hustle.com/v3
  baseurl_source: declared
  description: The Webhooks API from Hustle — 3 operation(s) for webhooks.
  name: Hustle Webhooks API
  phrasing_intents:
  - id: getWebhookRegistrations
    intent: List webhook registrations
    question: Which webhooks are set up to receive events?
  - id: postWebhookRegistrations
    intent: Create a webhook registration
    question: How do I start receiving webhook events for my account?
  - id: putWebhookRegistrationsById
    intent: Update a webhook registration
    question: Can I change the URL a webhook sends to?
  - id: deleteWebhookRegistrationsById
    intent: Delete a webhook registration
    question: How do I stop a webhook from receiving events?
  - id: postWebhookRegistrationsMockEvent
    intent: Send a mock webhook event
    question: Can I test my webhook URL without waiting for a real event?
  phrasing_ops: 5
  slug: hustle-webhooks-api
artifact_total: 34
asyncapis:
- description: ''
  name: Hustle Webhooks
  slug: hustle-webhooks
collections:
- collection_type: open
  name: Hustle Public Access Token API
  slug: open-hustle-access-token-api
- collection_type: open
  name: Hustle Public Access Token Agents API
  slug: open-hustle-agents-api
- collection_type: open
  name: Hustle Public Access Token Custom Fields API
  slug: open-hustle-custom-fields-api
- collection_type: open
  name: Hustle Public Access Token Groups API
  slug: open-hustle-groups-api
- collection_type: open
  name: Hustle Public Access Token Integrations API
  slug: open-hustle-integrations-api
- collection_type: open
  name: Hustle Public Access Token Leads API
  slug: open-hustle-leads-api
- collection_type: open
  name: Hustle Public Access Token Organizations API
  slug: open-hustle-organizations-api
- collection_type: open
  name: Hustle Public Access Token Tags API
  slug: open-hustle-tags-api
- collection_type: open
  name: Hustle Public Access Token Webhooks API
  slug: open-hustle-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/hustle/capabilities/hustle-capability-edges.yml
  title: Hustle Business Capability Map
  type: CapabilityMap
  url: capabilities/hustle-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hustle/skills/hustle-register-webhook.md
  title: ''
  type: AgentSkill
  url: skills/hustle-register-webhook.md
- group: agent
  href: https://artifacts.apis.io/hustle/mcp/hustle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hustle-mcp.yml
- group: other
  href: https://artifacts.apis.io/hustle/overlays/hustle-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hustle-public-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/hustle/agentic-access/hustle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hustle-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://hustle.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.hustle.com/v3/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://api.hustle.com/v3/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://api.hustle.com/v3/docs/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hustle.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://web.hustle.com/
- group: start
  title: ''
  type: Login
  url: https://admin.hustle.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://hustle.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hustle.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hustle.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hustle.com/
- group: auth
  href: https://artifacts.apis.io/hustle/security/hustle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hustle-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://hustle.com/security/
- group: auth
  href: https://artifacts.apis.io/hustle/security/hustle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hustle-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hustle/lifecycle/hustle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hustle-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/hustle/skills/hustle-upsert-and-tag-lead.md
  title: ''
  type: AgentSkill
  url: skills/hustle-upsert-and-tag-lead.md
- group: agent
  href: https://artifacts.apis.io/hustle/skills/hustle-track-message-delivery.md
  title: ''
  type: AgentSkill
  url: skills/hustle-track-message-delivery.md
- group: build
  href: https://artifacts.apis.io/hustle/packages/hustle-packages.yml
  title: ''
  type: Packages
  url: packages/hustle-packages.yml
- group: build
  href: https://artifacts.apis.io/hustle/packages/hustle-packages.yml
  title: ''
  type: SDKs
  url: packages/hustle-packages.yml
- group: commercial
  href: https://artifacts.apis.io/hustle/plans/hustle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hustle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hustle/rate-limits/hustle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hustle-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/hustle/changelog/hustle-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hustle-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.hustle.com/v3/docs/description.html
- group: start
  title: ''
  type: GettingStarted
  url: https://api.hustle.com/v3/docs/description.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hustle
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Hustle/hustle-public-api-samples
- group: company
  title: ''
  type: Blog
  url: https://hustle.com/resources/
- group: company
  title: ''
  type: BlogRSS
  url: https://hustle.com/feed/
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://hustle.com/acceptable-use-policy/
- group: commercial
  href: https://artifacts.apis.io/hustle/terms/hustle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hustle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hustle/privacy/hustle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hustle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hustle/compliance/hustle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hustle-compliance.yml
- group: other
  href: https://artifacts.apis.io/hustle/eligibility/hustle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hustle-eligibility.yml
created: '2026-07-17'
description: Hustle is an employee-owned text, video, and voice communications platform that lets organizations engage audiences at scale from a single interface. It combines broadcast texting, peer-to-peer 1:1 conversational texting, video messaging (Hustle Clips, Personalized Clips, and Hustle Stories), and an outbound dialer, and is used by nonprofits, educational institutions, commercial businesses, political campaigns, government agencies, and labor unions to reach people over the channels they already use. The Hustle Public API (v3) exposes a RESTful, OAuth2 client-credentials interface for managing agents, groups, leads, custom fields, tags, organizations, CRM integrations, message delivery status, and webhook registrations. Hustle was added to the API Evangelist network as a portfolio company of GV and Insight Partners and enriched from its public developer surface.
finops:
- has_sources: true
  method: derived
  name: Hustle Finops
  primary_unit: platform fee
  service_category: ''
  slug: hustle-finops
  template: false
image: https://hustle.com/wp-content/uploads/2026/05/cropped-ko-Hustle-10-logo-1200px-wide-1.png
layout: provider
modified: '2026-08-13'
name: Hustle
nav: Providers
network: true
overview: 'Hustle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Access Token API, Agents API, Custom Fields API, and 7 more. Tagged areas include Company, Enterprise, Messaging, SMS, and Peer-to-Peer Texting.


  The Hustle catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Hustle''s developer surface includes documentation, API reference, signup flow, pricing, changelog, getting-started guide, engineering blog, and 31 more developer resources.'
plans:
- name: Hustle Plans Pricing
  plan_count: 2
  slug: hustle-plans-pricing
- name: Hustle Price Estimates
  plan_count: 0
  slug: hustle-price-estimates
random_paper: 21
rate_limits:
- limit_count: 3
  name: Hustle Rate Limits
  slug: hustle-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Hustle API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 12
  slug: hustle-rules
scopes:
- name: Hustle Scopes
  scope_count: 0
  slug: hustle-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 65.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.52
  coverage:
    artifact_dirs: 40
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 31.8
    contract_quality: 58.8
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 66.7
  previous_composite: 65.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/hustle/hustle-2026-07-25T221742.png
security:
- kind: authentication
  name: Hustle Authentication
  slug: hustle-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Hustle Domain Security
  slug: hustle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Hustle Vulnerability Disclosure
  slug: hustle-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Hustle Trust Center
  slug: hustle-trust-center
  summary_line: SOC 2, CSA STAR
skill_count: 3
skills:
- name: Register and verify a Hustle webhook
  slug: hustle-register-webhook
  url: https://artifacts.apis.io/hustle/skills/hustle-register-webhook.md
- name: Track Hustle message delivery status
  slug: hustle-track-message-delivery
  url: https://artifacts.apis.io/hustle/skills/hustle-track-message-delivery.md
- name: Upsert a Hustle lead and tag them
  slug: hustle-upsert-and-tag-lead
  url: https://artifacts.apis.io/hustle/skills/hustle-upsert-and-tag-lead.md
slug: hustle
tags:
- Company
- Enterprise
- Messaging
- SMS
- Peer-to-Peer Texting
- Communications
- Marketing
- Civic Engagement
- Webhook
- OAuth
- Authentication
website: https://hustle.com
---
