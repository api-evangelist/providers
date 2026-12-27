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
  band: agent-aware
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
    event_surface_described: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Token-authenticated HTTP API behind the Charles conversational commerce platform. Clients authenticate against a per-tenant "universe" host and the central api.hello-charles.com service, then work wit
  name: Charles API
  slug: charles-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.hello-charles.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/charles-co/security/charles-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/charles-co-domain-security.yml
- group: build
  href: https://artifacts.apis.io/charles-co/packages/charles-co-packages.yml
  title: ''
  type: Packages
  url: packages/charles-co-packages.yml
- group: build
  href: https://artifacts.apis.io/charles-co/packages/charles-co-packages.yml
  title: ''
  type: SDKs
  url: packages/charles-co-packages.yml
- group: auth
  href: https://artifacts.apis.io/charles-co/authentication/charles-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/charles-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/charles-co/conventions/charles-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/charles-co-conventions.yml
- group: design
  href: https://artifacts.apis.io/charles-co/lifecycle/charles-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/charles-co-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hello-charles.com/
- group: agent
  href: https://artifacts.apis.io/charles-co/llms/charles-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/charles-co-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.hello-charles.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://c-commerce.github.io/charles-browser-sdk/
- group: docs
  title: ''
  type: Documentation
  url: https://c-commerce.github.io/charles-browser-sdk/
- group: docs
  title: ''
  type: APIReference
  url: https://c-commerce.github.io/charles-browser-sdk/
- group: build
  title: ''
  type: Integrations
  url: https://www.hello-charles.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://www.hello-charles.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.hello-charles.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.hello-charles.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/c-commerce
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/hello-charles/workspace/charles/
- group: start
  title: ''
  type: Login
  url: https://app.hello-charles.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.hello-charles.com/apply-for-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hello-charles.com/privacy-policy/
- group: other
  title: ''
  type: Imprint
  url: https://www.hello-charles.com/imprint/
- group: other
  href: https://artifacts.apis.io/charles-co/privacy/charles-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/charles-co-privacy-policy.yml
created: '2026-07-17'
description: Charles (charlesAI, hello-charles.com) is a Berlin-based conversational commerce and CRM platform that lets brands sell, market, and support customers over WhatsApp, Instagram, Facebook Messenger, and Webchat. Founded in 2019, the platform connects chat-app APIs (WhatsApp Business, Messenger) with e-commerce and CRM systems such as Shopify, Salesforce, SAP, and HubSpot, and layers AI agents over them to automate the full funnel from acquisition and conversion to retention while staying GDPR compliant. Charles exposes a token-authenticated HTTP API organized around per-tenant "universe" hosts, a public Postman workspace, and a (now deprecated) JavaScript/TypeScript browser SDK published to npm. It was surfaced as a portfolio lead of Speedinvest and enriched into the API Evangelist network from its public developer surface.
image: https://www.hello-charles.com/hubfs/feature_charles.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.hello-charles.com over HTTP.
  name: Charles Co MCP Server
  slug: charles-co
modified: '2026-10-06'
name: Charles Co
nav: Providers
network: true
overview: 'Charles Co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Conversational Commerce, Messaging, WhatsApp, and CRM.


  Charles Co''s developer surface includes authentication, documentation, API reference, engineering blog, support, signup flow, and 18 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 19.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/charles-co/charles-co-2026-07-25T205103.png
security:
- kind: authentication
  name: Charles Co Authentication
  slug: charles-co-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Charles Co Domain Security
  slug: charles-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: charles-co
tags:
- Company
- Conversational Commerce
- Messaging
- WhatsApp
- CRM
- Customer Service
- E-Commerce
- AI Agents
website: https://www.hello-charles.com/
---
