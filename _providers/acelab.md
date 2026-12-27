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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'The private production API behind the Acelab Material Hub web application and Revit add-in. It is not a published developer product: no OpenAPI, no API reference and no key-issuance flow is published '
  name: Acelab Material Hub Platform API
  slug: acelab-material-hub-platform-api
- description: A remote, anonymously reachable Model Context Protocol server serving search and retrieval over Acelab's public documentation and webinar library. It is provided by the Mintlify documentation platform
  name: Acelab Documentation MCP Server
  slug: acelab-documentation-mcp-server
artifact_total: 8
common:
- group: company
  title: ''
  type: Website
  url: https://www.acelabusa.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acelabusa.com/help-center
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.acelabusa.com/partner-help-center/getting-started/index
- group: operate
  title: ''
  type: Support
  url: https://www.acelabusa.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.acelabusa.com/resources
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.acelabusa.com/resources?type_equal=New+Features
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acelab-usa
- group: commercial
  title: ''
  type: Pricing
  url: https://www.acelabusa.com/pricing/architect-designers
- group: start
  title: ''
  type: SignUp
  url: https://app.acelabusa.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.acelabusa.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.acelabusa.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.acelabusa.com/privacy-policy
- group: other
  title: ''
  type: ContentSignal
  url: https://docs.acelabusa.com/robots.txt
- group: agent
  href: https://artifacts.apis.io/acelab/llms/acelab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acelab-llms.txt
- group: agent
  href: https://artifacts.apis.io/acelab/well-known/acelab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acelab-well-known.yml
- group: agent
  href: https://artifacts.apis.io/acelab/mcp/acelab-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acelab-mcp.yml
- group: auth
  href: https://artifacts.apis.io/acelab/authentication/acelab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acelab-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acelab/scopes/acelab-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/acelab-scopes.yml
- group: design
  href: https://artifacts.apis.io/acelab/conformance/acelab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acelab-conformance.yml
- group: build
  href: https://artifacts.apis.io/acelab/packages/acelab-packages.yml
  title: ''
  type: Packages
  url: packages/acelab-packages.yml
- group: commercial
  href: https://artifacts.apis.io/acelab/plans/acelab-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acelab-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acelab/rate-limits/acelab-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acelab-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/acelab/lifecycle/acelab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acelab-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/acelab/security/acelab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acelab-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/acelab/terms/acelab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/acelab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/acelab/privacy/acelab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acelab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/acelab/eligibility/acelab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/acelab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/acelab/ai-preferences/acelab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/acelab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/acelab/data-license/acelab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/acelab-data-license.yml
created: '2026-09-06'
description: 'Acelab is a Brooklyn, New York software company building Material Hub, an AI-assisted material intelligence platform for the architecture, engineering, construction and owner (AECO) market. Founded in 2019 by architecture graduates from Harvard and MIT, the platform lets architects, designers, owners and manufacturer partners research, compare, specify, document and track building products across a database of more than 200,000 items, with SpecPlanner, Smart Docs, schedules, sustainability conformance and vendor management on top. Its marquee integration is a bi-directional Autodesk Revit add-in that syncs materials, families, keynotes and schedules between the model and the Material Hub library; ACC360, Procore, SharePoint and "custom API" integrations are sold only on the Enterprise tier. Acelab does not publish a public developer program: the production platform API answers Bearer-token challenges and its Swagger surface is protected by HTTP Basic auth, while the only anonymously
  reachable machine surface is a documentation-search MCP server on the docs host.'
image: https://cdn.prod.website-files.com/69975a27432ddb9dcf949f22/69a700a421be3d2a922e2752_acelab%20logo%20black.svg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.acelabusa.com over streamable HTTP; 3 tools listed.
  name: Acelab MCP Server
  slug: acelab-mcp-yml
modified: '2026-09-06'
name: Acelab
nav: Providers
network: true
overview: 'Acelab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Architecture, Building Materials, and Design.


  Acelab''s developer surface includes documentation, getting-started guide, support, engineering blog, changelog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: Acelab Plans Pricing
  plan_count: 3
  slug: acelab-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Acelab Rate Limits
  slug: acelab-rate-limits
scopes:
- name: Acelab Scopes
  scope_count: 1
  slug: acelab-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 34.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 21
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  previous_composite: 36.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acelab/acelab-2026-10-11T092612.png
security:
- kind: authentication
  name: Acelab Authentication
  slug: acelab-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Acelab Domain Security
  slug: acelab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: acelab
tags:
- Company
- Construction
- Architecture
- Building Materials
- Design
- Sustainability
- Product Data
- AECO
- Revit
- Specification
website: https://www.acelabusa.com/
---
