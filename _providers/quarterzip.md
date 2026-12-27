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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: true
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
  score: 44.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Quarterzip Webhooks
  slug: quarterzip-webhooks
common:
- group: company
  title: ''
  type: Blog
  url: https://www.quarterzip.ai/blog
- group: company
  title: ''
  type: Website
  url: https://quarterzip.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.quarterzip.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.quarterzip.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.quarterzip.ai/sdk-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.quarterzip.ai/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://app.quarterzip.ai/
- group: operate
  href: https://artifacts.apis.io/quarterzip/changelog/quarterzip-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/quarterzip-changelog.yml
- group: agent
  href: https://artifacts.apis.io/quarterzip/llms/quarterzip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quarterzip-llms.txt
- group: design
  href: https://artifacts.apis.io/quarterzip/asyncapi/quarterzip-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/quarterzip-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/quarterzip/authentication/quarterzip-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quarterzip-authentication.yml
- group: design
  href: https://artifacts.apis.io/quarterzip/conventions/quarterzip-conventions.yml
  title: ''
  type: Conventions
  url: conventions/quarterzip-conventions.yml
- group: build
  href: https://artifacts.apis.io/quarterzip/packages/quarterzip-packages.yml
  title: ''
  type: Packages
  url: packages/quarterzip-packages.yml
- group: build
  href: https://artifacts.apis.io/quarterzip/packages/quarterzip-packages.yml
  title: ''
  type: SDKs
  url: packages/quarterzip-packages.yml
- group: design
  href: https://artifacts.apis.io/quarterzip/components/quarterzip-components.yml
  title: ''
  type: Components
  url: components/quarterzip-components.yml
- group: design
  href: https://artifacts.apis.io/quarterzip/lifecycle/quarterzip-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/quarterzip-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.quarterzip.ai/
- group: design
  href: https://artifacts.apis.io/quarterzip/conformance/quarterzip-conformance.yml
  title: ''
  type: Conformance
  url: conformance/quarterzip-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.quarterzip.ai/
- group: auth
  href: https://artifacts.apis.io/quarterzip/security/quarterzip-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quarterzip-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quarterzip/security/quarterzip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quarterzip-domain-security.yml
- group: other
  href: https://artifacts.apis.io/quarterzip/compliance/quarterzip-compliance.yml
  title: ''
  type: Attestations
  url: compliance/quarterzip-compliance.yml
created: '2026-07-17'
description: Quarterzip builds AI screenshare agents that deliver real-time, in-product user assistance. Its agent sees a user's screen, guides them by voice, and executes the steps alongside them in real time, powering onboarding, activation, and customer support at scale without additional headcount. Teams embed Quarterzip through a hosted Link URL or a client-side JavaScript SDK that launches a draggable in-app call (window.Quarterzip.open/close), and receive signed call.completed webhooks (Standard Webhooks HMAC) carrying transcripts and call ratings for CRM and analytics integration. Customers include Bloomreach, Apollo, Dovetail, Airspeed, and Zuper. Quarterzip is ISO 27001 certified.
image: https://cdn.prod.website-files.com/6894695956f5ee5691443986/6a4b45ff2d315efec1742406_poster.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at api.quarterzip.ai over HTTP.
  name: Quarterzip MCP Server
  slug: quarterzip
modified: '2026-10-06'
name: Quarterzip
nav: Providers
network: true
overview: 'Quarterzip is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Customer Service, Onboarding, and User Activation.


  The Quarterzip catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Quarterzip''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, changelog, authentication, and 15 more developer resources.'
random_paper: 31
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 37.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.29
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 51.2
    discoverability: 58.3
    operational_transparency: 40.5
  previous_composite: 37.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quarterzip/quarterzip-2026-09-02T152730.png
security:
- kind: authentication
  name: Quarterzip Authentication
  slug: quarterzip-authentication
  summary_line: workspace-token/hmac-signature · 2 schemes
- kind: domain-security
  name: Quarterzip Domain Security
  slug: quarterzip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Quarterzip Trust Center
  slug: quarterzip-trust-center
  summary_line: ISO 27001
slug: quarterzip
tags:
- Company
- AI Agents
- Customer Service
- Onboarding
- User Activation
- Screen Sharing
- Voice
- Webhook
- SDK
- Developer Tools
website: https://quarterzip.ai
---
