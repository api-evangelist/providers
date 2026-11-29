---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The Analytics API from Sequel — 2 operation(s) for analytics.
  name: Sequel Analytics API
  slug: sequel-analytics-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The Client API from Sequel — 2 operation(s) for client.
  name: Sequel Client API
  slug: sequel-client-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: Calls to managing companies
  name: Sequel Company API
  slug: sequel-company-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The company theme API from Sequel — 1 operation(s) for company theme.
  name: Sequel company theme API
  slug: sequel-company-theme-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The company theme fonts API from Sequel — 2 operation(s) for company theme fonts.
  name: Sequel company theme fonts API
  slug: sequel-company-theme-fonts-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The company theme overrides API from Sequel — 1 operation(s) for company theme overrides.
  name: Sequel company theme overrides API
  slug: sequel-company-theme-overrides-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: Calls to managing events
  name: Sequel Event API
  slug: sequel-event-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The event theme API from Sequel — 1 operation(s) for event theme.
  name: Sequel event theme API
  slug: sequel-event-theme-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The event theme overrides API from Sequel — 1 operation(s) for event theme overrides.
  name: Sequel event theme overrides API
  slug: sequel-event-theme-overrides-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The Media API from Sequel — 2 operation(s) for media.
  name: Sequel Media API
  slug: sequel-media-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: Calls to managing networking hubs
  name: Sequel Networking API
  slug: sequel-networking-api
- baseURL: https://api.introvoke.com/api/v1
  baseurl_source: declared
  description: The platform API from Sequel — 2 operation(s) for platform.
  name: Sequel Platform API
  slug: sequel-platform-api
artifact_total: 37
asyncapis:
- description: ''
  name: Sequel Webhooks
  slug: sequel-webhooks
collections:
- collection_type: open
  name: Introvoke Analytics API
  slug: open-sequel-analytics-api
- collection_type: open
  name: Introvoke Analytics Client API
  slug: open-sequel-client-api
- collection_type: open
  name: Introvoke Analytics company API
  slug: open-sequel-company-api
- collection_type: open
  name: Introvoke Analytics company theme API
  slug: open-sequel-company-theme-api
- collection_type: open
  name: Introvoke Analytics company theme fonts API
  slug: open-sequel-company-theme-fonts-api
- collection_type: open
  name: Introvoke Analytics company theme overrides API
  slug: open-sequel-company-theme-overrides-api
- collection_type: open
  name: Introvoke Analytics event API
  slug: open-sequel-event-api
- collection_type: open
  name: Introvoke Analytics event theme API
  slug: open-sequel-event-theme-api
- collection_type: open
  name: Introvoke Analytics event theme overrides API
  slug: open-sequel-event-theme-overrides-api
- collection_type: open
  name: Introvoke Analytics Media API
  slug: open-sequel-media-api
- collection_type: open
  name: Introvoke Analytics networking API
  slug: open-sequel-networking-api
- collection_type: open
  name: Introvoke Analytics platform API
  slug: open-sequel-platform-api
common:
- group: other
  href: https://artifacts.apis.io/sequel/overlays/sequel-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sequel-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://sequel.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.introvoke.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://docs.introvoke.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.introvoke.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/introvoke/sequel-react-quickstart
- group: operate
  title: ''
  type: Support
  url: https://help.sequel.io/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/introvoke
- group: commercial
  title: ''
  type: Pricing
  url: https://sequel.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://sequel.io/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://admin.sequel.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sequel.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sequel.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sequel.io/
- group: auth
  href: https://artifacts.apis.io/sequel/authentication/sequel-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sequel-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sequel/security/sequel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sequel-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sequel/well-known/sequel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sequel-well-known.yml
- group: agent
  href: https://artifacts.apis.io/sequel/mcp/sequel-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sequel-mcp.yml
- group: build
  href: https://artifacts.apis.io/sequel/packages/sequel-packages.yml
  title: ''
  type: Packages
  url: packages/sequel-packages.yml
- group: build
  href: https://artifacts.apis.io/sequel/packages/sequel-packages.yml
  title: ''
  type: SDKs
  url: packages/sequel-packages.yml
- group: design
  href: https://artifacts.apis.io/sequel/lifecycle/sequel-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sequel-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sequel/conventions/sequel-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sequel-conventions.yml
- group: design
  href: https://artifacts.apis.io/sequel/errors/sequel-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sequel-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sequel/data-model/sequel-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sequel-data-model.yml
- group: design
  href: https://artifacts.apis.io/sequel/conformance/sequel-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sequel-conformance.yml
- group: design
  href: https://artifacts.apis.io/sequel/components/sequel-components.yml
  title: ''
  type: Components
  url: components/sequel-components.yml
- group: design
  href: https://artifacts.apis.io/sequel/asyncapi/sequel-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sequel-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sequel/llms/sequel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sequel-llms.txt
- group: build
  href: https://artifacts.apis.io/sequel/mcp/sequel-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sequel-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/sequel/scopes/sequel-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sequel-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/sequel/plans/sequel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sequel-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sequel/rate-limits/sequel-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sequel-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/sequel/changelog/sequel-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sequel-changelog.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sequel.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sequel.io/
- group: company
  title: ''
  type: Blog
  url: https://sequel.io/blog
- group: agent
  href: https://artifacts.apis.io/sequel/skills/sequel-create-and-embed-event.md
  title: ''
  type: AgentSkill
  url: skills/sequel-create-and-embed-event.md
- group: agent
  href: https://artifacts.apis.io/sequel/skills/sequel-networking-hub-setup.md
  title: ''
  type: AgentSkill
  url: skills/sequel-networking-hub-setup.md
- group: commercial
  href: https://artifacts.apis.io/sequel/terms/sequel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sequel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sequel/privacy/sequel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sequel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sequel/compliance/sequel-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sequel-compliance.yml
- group: other
  href: https://artifacts.apis.io/sequel/eligibility/sequel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sequel-eligibility.yml
created: '2026-07-17'
description: Sequel is a webinar and virtual-event platform for data-driven marketing teams. It runs live, simulive, and on-demand event experiences directly on a company's own domain, capturing unified first-party engagement data (watch time, polls, questions, CTA clicks) and syncing it to CRMs like Salesforce, HubSpot, Marketo, and Pardot. Sequel exposes a REST API (the Introvoke API) for managing companies, events, presenters, organizers, registrants, networking hubs, customization/theming, analytics, simulive video, MediaHub assets, and webhooks, plus pre-built embeddable video/networking components, a JavaScript SDK, and an official hosted MCP server that gives AI agents read access to webinar transcripts for content repurposing.
finops:
- has_sources: true
  method: derived
  name: Sequel Finops
  primary_unit: up to 500 attendees per session
  service_category: ''
  slug: sequel-finops
  template: false
image: https://sequel.io/wp-content/themes/sequelio/assets/favicon-128x128.png
layout: provider
mcp_servers:
- description: Official Sequel MCP server. Makes event transcripts and audience/engagement data a native data source inside MCP-capable AI tools (the product page names Claude, ChatGPT, Microsoft Copilot and Gemini)
  name: Sequel MCP Server
  slug: sequel
modified: '2026-08-13'
name: Sequel
nav: Providers
network: true
overview: 'Sequel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Analytics API, Client API, Company API, and 9 more. Tagged areas include Company, Webinars, Virtual Events, Live Streaming, and Video.


  The Sequel catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Sequel''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, authentication, and 35 more developer resources.'
plans:
- name: Sequel Plans Pricing
  plan_count: 3
  slug: sequel-plans-pricing
- name: Sequel Price Estimates
  plan_count: 0
  slug: sequel-price-estimates
random_paper: 5
rate_limits:
- limit_count: 0
  name: Sequel Rate Limits
  slug: sequel-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Sequel API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 7
    warn: 8
  slug: sequel-rules
scopes:
- name: Sequel Scopes
  scope_count: 0
  slug: sequel-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 15.1
      score: 33.3
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 59.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.12
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 53.6
    developer_ergonomics: 62.5
    discoverability: 75.0
    operational_transparency: 40.5
  previous_composite: 63.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sequel/sequel-2026-08-17T081812.png
security:
- kind: authentication
  name: Sequel Authentication
  slug: sequel-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Sequel Domain Security
  slug: sequel-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Sequel Trust Center
  slug: sequel-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: Create and embed a Sequel webinar event
  slug: sequel-create-and-embed-event
- name: Set up and embed a Sequel networking hub
  slug: sequel-networking-hub-setup
slug: sequel
tags:
- Company
- Webinars
- Virtual Events
- Live Streaming
- Video
- Networking
- Marketing
- Event
- Webhook
website: https://sequel.io/
---
