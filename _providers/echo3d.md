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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful HTTP API for storing, querying, uploading, downloading, converting, compressing, organizing, versioning, and deleting 3D content entries (targets and holograms) in echo3D collections. Requests
  name: echo3D API
  slug: echo3d-api
artifact_total: 8
asyncapis:
- description: 'Event webhooks echo3D delivers to a subscriber-configured HTTPS endpoint when actions occur in a collection. Generated from the echo3D webhook documentation; every event shares one JSON payload shape '
  name: echo3D Webhooks
  slug: echo3d-webhooks-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/echo3d/plans/echo3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/echo3d-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/echo3d/security/echo3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echo3d-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.echo3d.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://console.echo3d.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.echo3d.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.echo3d.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.echo3d.com/quickstart/get-api-key
- group: start
  title: ''
  type: SignUp
  url: https://www.echo3d.com/signup
- group: start
  title: ''
  type: Login
  url: https://console.echo3d.com/#/auth/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.echo3d.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.echo3d.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/echo3Dco
- group: operate
  title: ''
  type: Support
  url: https://docs.echo3d.com/web-console/help-menu
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.echo3d.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.echo3d.com/privacy
- group: design
  title: ''
  type: Webhooks
  url: https://docs.echo3d.com/web-console/automate-pages/workflows/webhooks
- group: agent
  href: https://artifacts.apis.io/echo3d/mcp/echo3d-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/echo3d-mcp.yml
- group: agent
  href: https://artifacts.apis.io/echo3d/llms/echo3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/echo3d-llms.txt
- group: agent
  href: https://artifacts.apis.io/echo3d/well-known/echo3d-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/echo3d-well-known.yml
- group: build
  href: https://artifacts.apis.io/echo3d/packages/echo3d-packages.yml
  title: ''
  type: Packages
  url: packages/echo3d-packages.yml
- group: build
  href: https://artifacts.apis.io/echo3d/packages/echo3d-packages.yml
  title: ''
  type: SDKs
  url: packages/echo3d-packages.yml
- group: auth
  href: https://artifacts.apis.io/echo3d/authentication/echo3d-authentication.yml
  title: ''
  type: Authentication
  url: authentication/echo3d-authentication.yml
- group: auth
  href: https://artifacts.apis.io/echo3d/scopes/echo3d-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/echo3d-scopes.yml
- group: design
  href: https://artifacts.apis.io/echo3d/conventions/echo3d-conventions.yml
  title: ''
  type: Conventions
  url: conventions/echo3d-conventions.yml
- group: design
  href: https://artifacts.apis.io/echo3d/errors/echo3d-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/echo3d-problem-types.yml
- group: design
  href: https://artifacts.apis.io/echo3d/lifecycle/echo3d-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/echo3d-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/echo3d/data-model/echo3d-data-model.yml
  title: ''
  type: DataModel
  url: data-model/echo3d-data-model.yml
- group: design
  href: https://artifacts.apis.io/echo3d/components/echo3d-components.yml
  title: ''
  type: Components
  url: components/echo3d-components.yml
- group: design
  href: https://artifacts.apis.io/echo3d/conformance/echo3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/echo3d-conformance.yml
- group: docs
  href: https://artifacts.apis.io/echo3d/asyncapi/echo3d-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/echo3d-webhooks-asyncapi.yml
- group: commercial
  href: https://artifacts.apis.io/echo3d/terms/echo3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/echo3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/echo3d/privacy/echo3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/echo3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/echo3d/eligibility/echo3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/echo3d-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/echo3d/ai-preferences/echo3d-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/echo3d-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/echo3d/data-license/echo3d-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/echo3d-data-license.yml
created: '2026-07-17'
description: echo3D is a cloud-based 3D digital asset management (DAM) platform that lets enterprises and development teams store, secure, optimize, convert, version, and share 3D models, animations, scans, and interactive AR/VR content across their organization and beyond. It exposes a RESTful HTTP API at api.echo3d.com for uploading, querying, downloading, converting, compressing, organizing, and deleting 3D content entries in collections, plus first-party SDKs and plugins for Unity, Unreal Engine, Swift/iOS, JavaScript/web, React, React Native, Flutter, Python, Blender, NVIDIA Omniverse, Adobe Substance 3D, and Autodesk 3ds Max. The platform adds event webhooks, an MCP server for AI clients, AI agents for deduplication and watermarking, WebAR delivery, and cross-platform 3D content optimization.
finops:
- has_sources: true
  method: derived
  name: echo3D Finops
  primary_unit: ''
  service_category: ''
  slug: echo3d-finops
  template: true
image: https://static.wixstatic.com/media/c42fea_29a84adfa04046e69529e73ba3417d5d~mv2.png
layout: provider
mcp_servers:
- description: The echo3D Model Context Protocol (MCP) server lets any MCP-compatible AI client (Claude, ChatGPT, Gemini, Cursor, and others) manage an echo3D 3D collection using natural language.
  name: echo3D MCP Server
  slug: echo3d
modified: '2026-07-19'
name: echo3D
nav: Providers
network: true
overview: 'echo3D is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D, Augmented Reality, Virtual Reality, and Digital Asset Management.


  The echo3D catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  echo3D''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 28 more developer resources.'
plans:
- name: echo3D Plans Pricing
  plan_count: 2
  slug: echo3d-plans-pricing
random_paper: 6
scopes:
- name: echo3D Scopes
  scope_count: 14
  slug: echo3d-scopes
  summary_line: 14 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 45.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 47.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/echo3d/echo3d-2026-07-25T212938.png
security:
- kind: authentication
  name: echo3D Authentication
  slug: echo3d-authentication
  summary_line: apiKey/oidc · 5 schemes
- kind: domain-security
  name: echo3D Domain Security
  slug: echo3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: echo3d
tags:
- Company
- 3D
- Augmented Reality
- Virtual Reality
- Digital Asset Management
- 3D Models
- Content Delivery
- Developer Tools
- SDK
- WebAR
website: https://www.echo3d.com/
---
