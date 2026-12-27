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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: MailerLite Agentic Access
  operation_count: 6
  slug: mailerlite-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- description: 'The MailerLite Classic API serves legacy MailerLite Classic accounts. New integrations should target the current API at connect.mailerlite.com. Corrected 2026-08-13: the Classic documentation host is '
  name: MailerLite Classic API (Legacy)
  slug: mailerlite-classic-api
- baseURL: https://api.mailerlite.com/api/v2
  baseurl_source: declared
  description: The webhook API from MailerLite — 3 operation(s) for webhook.
  name: MailerLite Webhook API
  phrasing_intents:
  - id: createWebhook
    intent: List webhooks
    question: Which webhooks are set up for my account?
  - id: postWebhooks
    intent: Create a webhook
    question: How do I send MailerLite events to my own server?
  - id: showWebhookById
    intent: Get a webhook
    question: What URL and event does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  - id: getCountOfWebhooks
    intent: Count webhooks
    question: How many webhooks do I have set up?
  phrasing_ops: 6
  slug: mailerlite-webhook-api
artifact_total: 24
asyncapis:
- description: AsyncAPI 2.6 description of MailerLite's outbound webhook surface. MailerLite delivers event notifications by issuing HTTP POST requests with a JSON body to a callback URL the customer registers throu
  name: MailerLite Webhooks
  slug: mailerlite-webhooks-asyncapi
collections:
- collection_type: open
  name: MailerLite Automations API
  slug: open-mailerlite-automations-api
- collection_type: open
  name: MailerLite Automations Campaigns API
  slug: open-mailerlite-campaigns-api
- collection_type: open
  name: MailerLite Automations Fields API
  slug: open-mailerlite-fields-api
- collection_type: open
  name: MailerLite Automations Forms API
  slug: open-mailerlite-forms-api
- collection_type: open
  name: MailerLite Automations Groups API
  slug: open-mailerlite-groups-api
- collection_type: open
  name: MailerLite Automations Segments API
  slug: open-mailerlite-segments-api
- collection_type: open
  name: MailerLite Automations Subscribers API
  slug: open-mailerlite-subscribers-api
- collection_type: open
  name: MailerLite Automations Webhooks API
  slug: open-mailerlite-webhooks-api
- collection_type: open
  name: MailerLite API
  slug: open-mailerlite
common:
- group: other
  href: https://artifacts.apis.io/mailerlite/capabilities/mailerlite-capability-edges.yml
  title: MailerLite Business Capability Map
  type: CapabilityMap
  url: capabilities/mailerlite-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mailerlite/agentic-access/mailerlite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mailerlite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mailerlite/security/mailerlite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailerlite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mailerlite/authentication/mailerlite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailerlite-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mailerlite-international
- group: company
  title: ''
  type: Website
  url: https://www.mailerlite.com/
- group: start
  title: ''
  type: Portal
  url: https://developers.mailerlite.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mailerlite
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mailerlite.com/pricing
- group: commercial
  href: https://artifacts.apis.io/mailerlite/plans/mailerlite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailerlite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mailerlite/rate-limits/mailerlite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailerlite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailerlite/finops/mailerlite-finops.yml
  title: ''
  type: FinOps
  url: finops/mailerlite-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.mailerlite.com/integrations
- group: agent
  title: MailerLite MCP Server
  type: MCPServer
  url: https://mcp.mailerlite.com/mcp
- group: agent
  href: https://artifacts.apis.io/mailerlite/mcp/mailerlite-mcp.yml
  title: MCP Server Manifest
  type: MCPServer
  url: mcp/mailerlite-mcp.yml
- group: build
  href: https://artifacts.apis.io/mailerlite/mcp/mailerlite-tool-crosswalk.yml
  title: MCP to REST Tool Crosswalk
  type: ToolCrosswalk
  url: mcp/mailerlite-tool-crosswalk.yml
- group: agent
  title: Agent Skills (published by MailerLite)
  type: AgentSkill
  url: https://github.com/mailerlite/mailerlite-skills
- group: agent
  href: https://artifacts.apis.io/mailerlite/skills/_index.yml
  title: Agent Skills Index
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/mailerlite/llms/mailerlite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailerlite-llms.txt
- group: build
  href: https://artifacts.apis.io/mailerlite/packages/mailerlite-packages.yml
  title: ''
  type: Packages
  url: packages/mailerlite-packages.yml
- group: build
  href: https://artifacts.apis.io/mailerlite/packages/mailerlite-packages.yml
  title: ''
  type: SDKs
  url: packages/mailerlite-packages.yml
- group: build
  href: https://artifacts.apis.io/mailerlite/cli/mailerlite-cli.yml
  title: ''
  type: CLI
  url: cli/mailerlite-cli.yml
- group: design
  href: https://artifacts.apis.io/mailerlite/conventions/mailerlite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailerlite-conventions.yml
- group: design
  href: https://artifacts.apis.io/mailerlite/errors/mailerlite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailerlite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mailerlite/data-model/mailerlite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mailerlite-data-model.yml
- group: design
  href: https://artifacts.apis.io/mailerlite/lifecycle/mailerlite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mailerlite-lifecycle.yml
- group: operate
  title: MailerLite Status
  type: StatusPage
  url: https://status.mailerlite.com/
- group: docs
  href: https://artifacts.apis.io/mailerlite/asyncapi/mailerlite-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/mailerlite-webhooks-asyncapi.yml
- group: design
  title: Webhooks
  type: Webhooks
  url: https://developers.mailerlite.com/api/webhooks
- group: agent
  href: https://artifacts.apis.io/mailerlite/well-known/mailerlite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailerlite-well-known.yml
- group: other
  title: Content Signals Policy (robots.txt)
  type: ContentSignal
  url: https://www.mailerlite.com/robots.txt
- group: auth
  href: https://artifacts.apis.io/mailerlite/security/mailerlite-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mailerlite-vulnerability-disclosure.yml
- group: auth
  title: Responsible Disclosure Program
  type: Security
  url: https://www.mailerlite.com/legal/responsible-disclosure-program
- group: auth
  href: https://artifacts.apis.io/mailerlite/security/mailerlite-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mailerlite-trust-center.yml
- group: auth
  title: Security and Compliance
  type: Compliance
  url: https://www.mailerlite.com/trust-page
- group: design
  href: https://artifacts.apis.io/mailerlite/conformance/mailerlite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailerlite-conformance.yml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-subscribers-api-overlay.yaml
  title: Subscribers API Overlay
  type: Overlay
  url: overlays/mailerlite-subscribers-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-groups-api-overlay.yaml
  title: Groups API Overlay
  type: Overlay
  url: overlays/mailerlite-groups-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-segments-api-overlay.yaml
  title: Segments API Overlay
  type: Overlay
  url: overlays/mailerlite-segments-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-fields-api-overlay.yaml
  title: Fields API Overlay
  type: Overlay
  url: overlays/mailerlite-fields-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-campaigns-api-overlay.yaml
  title: Campaigns API Overlay
  type: Overlay
  url: overlays/mailerlite-campaigns-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-automations-api-overlay.yaml
  title: Automations API Overlay
  type: Overlay
  url: overlays/mailerlite-automations-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-forms-api-overlay.yaml
  title: Forms API Overlay
  type: Overlay
  url: overlays/mailerlite-forms-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mailerlite/overlays/mailerlite-webhooks-api-overlay.yaml
  title: Webhooks API Overlay
  type: Overlay
  url: overlays/mailerlite-webhooks-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.mailerlite.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.mailerlite.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.mailerlite.com/api/subscribers
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.mailerlite.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://www.mailerlite.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.mailerlite.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.mailerlite.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.mailerlite.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mailerlite.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mailerlite.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/mailerlite/terms/mailerlite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mailerlite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mailerlite/privacy/mailerlite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mailerlite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mailerlite/compliance/mailerlite-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mailerlite-compliance.yml
- group: other
  href: https://artifacts.apis.io/mailerlite/eligibility/mailerlite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mailerlite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mailerlite/ai-preferences/mailerlite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mailerlite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mailerlite/data-license/mailerlite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mailerlite-data-license.yml
created: '2026-05-08'
description: MailerLite is an email marketing and automation platform used by creators, e-commerce sellers and small businesses to build lists, send campaigns and run behavioural automations. The current REST API at connect.mailerlite.com exposes subscribers, groups, segments, custom fields, campaigns, automations, forms, webhooks, batching, and a full e-commerce surface (shops, products, categories, customers, orders, carts) that drives abandoned-cart and post-purchase automations. Authentication is a bearer API key minted in the dashboard; responses are cursor-paginated and the API version can be pinned with an X-Version date header. Alongside the REST API, MailerLite ships six official SDKs, a first-party Go CLI with an interactive TUI, a published Agent Skill, and a hosted OAuth-protected MCP server at mcp.mailerlite.com exposing roughly 76 tools to AI assistants. A legacy Classic API v2 still serves older accounts.
finops:
- has_sources: true
  method: derived
  name: MailerLite Finops
  primary_unit: subscriber tier
  service_category: ''
  slug: mailerlite-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mailerlite.png
layout: provider
mcp_servers:
- description: ''
  name: MailerLite MCP Server
  slug: mailerlite-mcp-server
modified: '2026-08-13'
name: MailerLite
nav: Providers
network: true
overview: 'MailerLite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Webhook API, and 1 more. Tagged areas include Email Marketing, Automation, Newsletters, Subscribers, and Campaigns.


  The MailerLite catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MailerLite''s developer surface includes authentication, developer portal, pricing, CLI, documentation, API reference, getting-started guide, and 53 more developer resources.'
plans:
- name: MailerLite Plans Pricing
  plan_count: 4
  slug: mailerlite-plans-pricing
- name: MailerLite Price Estimates
  plan_count: 0
  slug: mailerlite-price-estimates
random_paper: 24
rate_limits:
- limit_count: 2
  name: MailerLite Rate Limits
  slug: mailerlite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: MailerLite — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: mailerlite-asyncapi-spectral-rules
score:
  band: exemplar
  composite: 72.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 20.4
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 72.27
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.8
    catalog_earned_first_party: 20.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 29.5
    contract_quality: 57.7
    developer_ergonomics: 88.4
    discoverability: 75.0
    operational_transparency: 59.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 72.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mailerlite/mailerlite-2026-06-20T184854.png
security:
- kind: authentication
  name: MailerLite Authentication
  slug: mailerlite-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: MailerLite Domain Security
  slug: mailerlite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MailerLite Vulnerability Disclosure
  slug: mailerlite-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: MailerLite Trust Center
  slug: mailerlite-trust-center
  summary_line: ISO/IEC 27001:2022, PCI DSS, GDPR, EU-U.S. Data Privacy Framework, Swiss-U.S. Data Privacy Framework, UK Extension to the EU-U.S. Data Privacy Framework
skill_count: 1
skills:
- name: MailerLite
  slug: mailerlite
slug: mailerlite
tags:
- Email Marketing
- Automation
- Newsletters
- Subscribers
- Campaigns
- Webhook
- E-Commerce
- Segmentation
- Transactional Email
- MCP
- Email
website: https://www.mailerlite.com/
---
