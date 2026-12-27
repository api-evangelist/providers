---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.1
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Chord's hosted Model Context Protocol server — a remote, OAuth-protected, read-only window into a customer's Chord data warehouse. Fourteen documented tools cover schema search, saved views, prior que
  name: Chord MCP
  slug: chord-mcp
- description: The HTTP ingest surface of the Chord customer data platform. Backend systems POST track and identify events to /api/track and /api/identify, authenticated with a per-source write key (X-Write-Key head
  name: Chord CDP Ingest API
  slug: chord-cdp-ingest-api
- description: Read API for activated audiences. Once the Dynamic Audiences API destination is enabled on an account, a sync mirrors a custom audience into the API and a server-side GET on /audiences returns that us
  name: Chord Audiences API
  slug: chord-audiences-api
artifact_total: 15
asyncapis:
- description: ''
  name: Chord Commerce Events
  slug: chord-commerce-events
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/chordcommerce/chord-copilot/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/chord-commerce/security/chord-commerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chord-commerce-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chordcommerce.com
- group: other
  title: ''
  type: Platform
  url: https://www.chordcommerce.com/platform
- group: other
  title: ''
  type: AI
  url: https://www.chordcommerce.com/platform/agents
- group: other
  title: ''
  type: CDP
  url: https://www.chordcommerce.com/platform/data-foundation
- group: other
  title: ''
  type: ContextLayer
  url: https://www.chordcommerce.com/platform/context-layer
- group: docs
  title: ''
  type: Documentation
  url: https://docs.chord.co
- group: docs
  title: ''
  type: OMSDocumentation
  url: https://docs.chord.co/oms
- group: docs
  title: ''
  type: APIReference
  url: https://docs.chord.co/sdk-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.chord.co/analytics-developer-docs
- group: other
  title: ''
  type: EventTracking
  url: https://docs.chord.co/chord-event-tracking
- group: other
  title: ''
  type: DataPlatform
  url: https://docs.chord.co/chord-data-platform
- group: other
  title: ''
  type: Copilot
  url: https://docs.chord.co/chord-copilot-chat
- group: build
  title: ''
  type: AnthropicIntegration
  url: https://docs.chord.co/chord-ai-models-powered-by-anthropic
- group: agent
  href: https://artifacts.apis.io/chord-commerce/mcp/chord-commerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chord-commerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chord-commerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/chord-commerce/llms/chord-commerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chord-commerce-llms.txt
- group: build
  href: https://artifacts.apis.io/chord-commerce/packages/chord-commerce-packages.yml
  title: ''
  type: Packages
  url: packages/chord-commerce-packages.yml
- group: build
  href: https://artifacts.apis.io/chord-commerce/packages/chord-commerce-packages.yml
  title: ''
  type: SDKs
  url: packages/chord-commerce-packages.yml
- group: auth
  href: https://artifacts.apis.io/chord-commerce/authentication/chord-commerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chord-commerce-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chord-commerce/scopes/chord-commerce-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chord-commerce-scopes.yml
- group: agent
  href: https://artifacts.apis.io/chord-commerce/well-known/chord-commerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chord-commerce-well-known.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/conventions/chord-commerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chord-commerce-conventions.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/errors/chord-commerce-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/chord-commerce-error-codes.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/conformance/chord-commerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chord-commerce-conformance.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/lifecycle/chord-commerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chord-commerce-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chord.co
- group: operate
  href: https://artifacts.apis.io/chord-commerce/changelog/chord-commerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chord-commerce-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://chord.launchnotes.io
- group: design
  href: https://artifacts.apis.io/chord-commerce/asyncapi/chord-commerce-events.yml
  title: ''
  type: Webhooks
  url: asyncapi/chord-commerce-events.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/components/chord-commerce-components.yml
  title: ''
  type: Components
  url: components/chord-commerce-components.yml
- group: design
  href: https://artifacts.apis.io/chord-commerce/data-model/chord-commerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chord-commerce-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/chord-commerce/plans/chord-commerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chord-commerce-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chord-commerce/rate-limits/chord-commerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chord-commerce-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.chordcommerce.com/resources/insights
- group: other
  title: ''
  type: CaseStudies
  url: https://www.chordcommerce.com/resources/case-studies
- group: build
  title: ''
  type: Integrations
  url: https://www.chordcommerce.com/integrations
- group: company
  title: ''
  type: About
  url: https://www.chordcommerce.com/about
- group: operate
  title: ''
  type: Support
  url: https://www.chordcommerce.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chordcommerce.com/request-a-demo
- group: start
  title: ''
  type: Demo
  url: https://www.chordcommerce.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://hub.chord.co/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chordcommerce.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chordcommerce.com/legal/privacy-policy
- group: auth
  title: ''
  type: SecurityMeasures
  url: https://www.chordcommerce.com/legal/security-measures
- group: other
  title: ''
  type: DataProcessingAddendum
  url: https://www.chordcommerce.com/legal/data-processing-addendum
- group: other
  title: ''
  type: Subprocessors
  url: https://www.chordcommerce.com/legal/subprocessors
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chordcommerce
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chordcommerce
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/arfa
- group: commercial
  href: https://artifacts.apis.io/chord-commerce/terms/chord-commerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chord-commerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chord-commerce/privacy/chord-commerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chord-commerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chord-commerce/eligibility/chord-commerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chord-commerce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chord-commerce/ai-preferences/chord-commerce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chord-commerce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chord-commerce/data-license/chord-commerce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chord-commerce-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chordcommerce/community-skills
created: '2026-05-25'
description: 'Chord is a New York / Santa Barbara-based commerce data and AI platform founded in 2021 by Bryan Mahoney (CEO) and Henry Davis (President & Chairman), both former Glossier executives. Chord began as a headless commerce backbone built on top of Solidus — the open-source Spree Commerce fork written in Ruby on Rails — and has since evolved into an AI-native commerce data platform with three layers: a Data Foundation that unifies sources such as Shopify, ad platforms, and CDPs; a Context Stack that grounds AI in store-specific business context; and a set of Agents that take action across the commerce stack. Its current product surface includes Chord OMS (a Solidus-based order management system covering orders, products, promotions, subscriptions, affiliates, gift cards, returns, shipping, tax, and digital products documented at chord.stoplight.io), Chord CDP (customer data platform with identity resolution, RFM scoring, customer lifetime revenue, and destination activations), Chord
  Event Tracking (client- and server-side eventing with Shopify Web Pixel integration and consent management via OneTrust and Shopify Customer Privacy API), Chord Data Platform (analytics, predictive modeling, attribution, recommendations, Fivetran ingestion, GA4 compatibility), and Chord AI / Copilot Chat, powered by Anthropic Claude (Opus 4.5 for SQL generation, Haiku 4.5 for response generation and classification) with charts, monitors, context modeling, and natural-language data querying. Chord''s GitHub org (github.com/chordcommerce) maintains a fleet of Solidus extensions (solidus_stripe, solidus_braintree, solidus_paypal_braintree, solidus_subscriptions, solidus_virtual_gift_card, solidus_importer, solidus_avatax_certified), a consent-manager TypeScript library, a Jitsu fork for event ingestion, and example repos for eventing and analytics. Notable customers include Sonos, Blue Bottle Coffee, Rodan + Fields, MrBeast, and Ritual. Funding has come from M13 Ventures, Equal Ventures,
  Act One Ventures, Chingona Ventures, and CEAS Investments, with an $18M Series A reported by TechCrunch in 2021. The commercial model is sales-led with custom enterprise pricing gated behind a demo request.'
finops:
- has_sources: true
  method: derived
  name: Chord Finops
  primary_unit: ''
  service_category: ''
  slug: chord-commerce-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chord-commerce.png
layout: provider
mcp_servers:
- description: 'Chord''s hosted MCP server. Gives an MCP client a read-only window into the customer''s Chord data warehouse: schema search, saved views, prior question/SQL pairs, org SQL conventions, table preview, re'
  name: Chord MCP Server
  slug: chord-copilot
modified: '2026-08-13'
name: Chord
nav: Providers
network: true
overview: 'Chord is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Commerce, Composable Commerce, Headless Commerce, Order Management, and OMS.


  The Chord catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Chord''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, release notes, engineering blog, and 50 more developer resources.'
plans:
- name: Chord Plans Pricing
  plan_count: 0
  slug: chord-commerce-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Chord Rate Limits
  slug: chord-commerce-rate-limits
scopes:
- name: Chord Scopes
  scope_count: 5
  slug: chord-commerce-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    base: 43.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.3
  coverage:
    artifact_dirs: 32
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 80.0
    operational_transparency: 40.5
  previous_composite: 46.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chord-commerce/chord-commerce-2026-06-20T174322.png
security:
- kind: authentication
  name: Chord Authentication
  slug: chord-commerce-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Chord Domain Security
  slug: chord-commerce-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: chord-activation-health
  slug: chord-commerce-activation-health
  url: https://artifacts.apis.io/chord-commerce/skills/chord-commerce-activation-health.md
- name: chord-copilot
  slug: chord-commerce-copilot
  url: https://artifacts.apis.io/chord-commerce/skills/chord-commerce-copilot.md
- name: chord-daily-insights
  slug: chord-commerce-daily-insights
  url: https://artifacts.apis.io/chord-commerce/skills/chord-commerce-daily-insights.md
- name: chord-metric-verify
  slug: chord-commerce-metric-verify
  url: https://artifacts.apis.io/chord-commerce/skills/chord-commerce-metric-verify.md
slug: chord-commerce
tags:
- Commerce
- Composable Commerce
- Headless Commerce
- Order Management
- OMS
- Customer Data Platform
- CDP
- Event Tracking
- Commerce Analytics
- Customer Lifetime Value
- AI Agents
- Commerce Copilot
- Solidus
- Spree
- Ruby on Rails
- Shopify
- Direct to Consumer
website: https://www.chordcommerce.com
---
