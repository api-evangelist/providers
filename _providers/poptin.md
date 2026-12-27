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
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: na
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
  score: 50.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Poptin Agentic Access
  operation_count: 43
  slug: poptin-agentic-access
  summary_line: 43 operations · 28 acting
api_count: 1
apis:
- baseURL: https://api.popt.in/v1
  baseurl_source: declared
  description: 'Poptin public REST API (v1) for automating a Poptin account: list and manage poptins (popups and embedded forms), contacts, conversions, email campaigns and background jobs. Authenticated with account'
  name: Poptin REST API v1
  phrasing_intents:
  - id: showBulkJob
    intent: Poll a background bulk job
    question: How do I check whether a bulk contact import finished?
  - id: listCampaigns
    intent: List email campaigns
    question: Which email campaigns are still sending or paused?
  - id: campaignAnalytics
    intent: Get overall campaign performance
    question: How many emails did my campaigns send, open and click in a date range?
  - id: deleteCampaign
    intent: Permanently delete a campaign
    question: Can I delete a campaign I no longer need?
  - id: showCampaign
    intent: Get one email campaign's stats
    question: How many sends, opens and clicks did a specific campaign get?
  - id: endCampaign
    intent: Mark a paused campaign as completed
    question: How do I stop a paused campaign from continuing?
  - id: pauseCampaign
    intent: Pause a sending or queued campaign
    question: How do I temporarily stop a campaign that is still sending?
  - id: resumeCampaign
    intent: Resume a paused campaign
    question: How do I restart a campaign I paused?
  phrasing_ops: 43
  slug: poptin-rest-api
- description: 'Hosted remote MCP server (Streamable HTTP) that lets AI assistants explore and act on a Poptin account after an OAuth sign-in: popups and embedded forms, email campaigns, segments, contact properties '
  name: Poptin MCP
  slug: poptin-mcp
- description: 'Poptin''s developer-facing surface. The hosted embed script renders popups, bars, sidebars, full-screen and mobile surfaces plus embedded forms into a host page, fires documented DOM CustomEvents with '
  name: Poptin Embed & Events
  slug: poptin-embed-events
artifact_total: 21
asyncapis:
- description: ''
  name: Poptin Webhooks
  slug: poptin-webhooks
common:
- group: design
  href: https://artifacts.apis.io/poptin/conventions/poptin-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/poptin-conventions.yml
- group: agent
  href: https://artifacts.apis.io/poptin/agentic-access/poptin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/poptin-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/poptin/finops/poptin-finops.yml
  title: ''
  type: FinOps
  url: finops/poptin-finops.yml
- group: design
  href: https://artifacts.apis.io/poptin/rules/poptin-rules.yml
  title: ''
  type: Spectral
  url: rules/poptin-rules.yml
- group: design
  href: https://artifacts.apis.io/poptin/json-ld/poptin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/poptin-context.jsonld
- group: design
  href: https://artifacts.apis.io/poptin/vocabulary/poptin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/poptin-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/poptin/data-model/poptin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/poptin-data-model.yml
- group: design
  href: https://artifacts.apis.io/poptin/conventions/poptin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/poptin-conventions.yml
- group: design
  href: https://artifacts.apis.io/poptin/errors/poptin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/poptin-problem-types.yml
- group: other
  href: https://artifacts.apis.io/poptin/hosts/poptin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/poptin-hosts.yml
- group: build
  href: https://artifacts.apis.io/poptin/integrations/poptin-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/poptin-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/poptin/vendors/poptin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/poptin-vendors.yml
- group: build
  href: https://artifacts.apis.io/poptin/packages/poptin-packages.yml
  title: ''
  type: SDKs
  url: packages/poptin-packages.yml
- group: company
  title: ''
  type: Website
  url: https://poptin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.poptin.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.poptin.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.poptin.com/en/article/create-your-first-poptin-7vpqx1/
- group: operate
  title: ''
  type: Support
  url: https://www.poptin.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.poptin.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.poptin.com/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poptin.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.popt.in/register
- group: start
  title: ''
  type: Login
  url: https://app.popt.in/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poptin.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poptin.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/poptins
- group: build
  title: ''
  type: Integrations
  url: https://www.poptin.com/integrations/
- group: operate
  title: ''
  type: ChangeLog
  url: https://headwayapp.co/poptin-com-updates
- group: operate
  href: https://artifacts.apis.io/poptin/changelog/poptin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/poptin-changelog.yml
- group: build
  href: https://artifacts.apis.io/poptin/packages/poptin-packages.yml
  title: ''
  type: Packages
  url: packages/poptin-packages.yml
- group: agent
  href: https://artifacts.apis.io/poptin/llms/poptin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poptin-llms.txt
- group: design
  href: https://artifacts.apis.io/poptin/components/poptin-components.yml
  title: ''
  type: Components
  url: components/poptin-components.yml
- group: design
  href: https://artifacts.apis.io/poptin/asyncapi/poptin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/poptin-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/poptin/authentication/poptin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/poptin-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/poptin/plans/poptin-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poptin-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/poptin/rate-limits/poptin-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/poptin-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/poptin/lifecycle/poptin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/poptin-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/poptin/conformance/poptin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/poptin-conformance.yml
- group: auth
  href: https://artifacts.apis.io/poptin/security/poptin-trust-center.yml
  title: ''
  type: Compliance
  url: security/poptin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/poptin/security/poptin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/poptin-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/poptin/security/poptin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poptin-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.poptin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.poptin.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://developers.poptin.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.poptin.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.poptin.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Poptin-LTD
- group: commercial
  title: ''
  type: Pricing
  url: https://www.poptin.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poptin.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poptin.com/terms-of-service
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/poptin-ltd/Poptin-MCP
created: '2026-08-12'
description: Poptin is an Israeli-founded, no-code conversion and lifecycle marketing platform that bundles website popups, bars, embedded forms, coupons, email campaigns, email automation, contact management, audience segmentation and website tracking into a single SaaS product for ecommerce stores, SaaS companies, agencies and small businesses. Delivery is a hosted embed script (cdn.popt.in/pixel.js) installed via first-party plugins for WordPress, Shopify, Wix, Magento 2 and other platforms. Developers get a public REST API v1 at api.popt.in/v1, documented on the developers.poptin.com portal, using account-scoped bearer API keys (pk_live_) to manage poptins, contacts, conversions, email campaigns and async jobs; a hosted remote MCP server at mcp.popt.in/mcp with OAuth sign-in for AI assistants; client-side DOM events and callbacks from the embed; and an outbound per-popup Webhooks integration.
finops:
- has_sources: true
  method: derived
  name: Poptin Finops
  primary_unit: subscription
  service_category: ''
  slug: poptin-finops
  template: false
image: https://cdn.popt.in/poptin-website/images/common/header/site-logo-dark.svg
json_schemas:
- name: SendCampaignTestEmailRequest
  property_count: 3
  slug: poptin-send-campaign-test-email-request
- name: SendTemplateEmailRequest
  property_count: 9
  slug: poptin-send-template-email-request
- name: StoreFieldRequest
  property_count: 6
  slug: poptin-store-field-request
- name: UpdateContactRequest
  property_count: 4
  slug: poptin-update-contact-request
- name: UpdateFieldRequest
  property_count: 3
  slug: poptin-update-field-request
- name: UpsertContactRequest
  property_count: 5
  slug: poptin-upsert-contact-request
jsonld:
- class_count: 77
  name: Poptin Context
  property_count: 111
  slug: poptin-context
layout: provider
mcp_servers:
- description: Poptin's hosted remote MCP server (Streamable HTTP) for AI assistants. Users sign in to Poptin with OAuth and choose an account; the server can explore and act on popups and embedded forms, email camp
  name: Poptin MCP
  slug: poptin-mcp
modified: '2026-12-03'
name: Poptin
nav: Providers
network: true
overview: 'Poptin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including REST API v1, and 2 more. Tagged areas include Company, Marketing, Email Marketing, Marketing Automation, and Lead Generation.


  The Poptin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Poptin''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, changelog, and 44 more developer resources.'
plans:
- name: Poptin Plans Pricing
  plan_count: 6
  slug: poptin-plans-pricing
- name: Poptin Price Estimates
  plan_count: 0
  slug: poptin-price-estimates
random_paper: 26
rate_limits:
- limit_count: 2
  name: Poptin Rate Limits
  slug: poptin-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Poptin API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: poptin-rules
score:
  band: exemplar
  composite: 70.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 66.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.17
  coverage:
    artifact_dirs: 35
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 35.6
    contract_quality: 85.2
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 45.2
  previous_composite: 70.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/poptin/poptin-2026-08-17T081328.png
security:
- kind: authentication
  name: Poptin Authentication
  slug: poptin-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Poptin Domain Security
  slug: poptin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Poptin Trust Center
  slug: poptin-trust-center
  summary_line: ISO/IEC 27001:2013, ISO 27001 compliant infrastructure
slug: poptin
tags:
- Company
- Marketing
- Email Marketing
- Marketing Automation
- Lead Generation
- Conversion Optimization
- Forms
- Popups
- Contact Management
- Webhook
- E-Commerce
- Software-as-a-Service
website: https://poptin.com/
---
