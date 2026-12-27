---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_server: documented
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Daylight's partner/product API surface at api.daylight.ai, protected by OAuth2 / OpenID Connect (Bearer token, authorization server at auth.app.daylight.ai). Access is authenticated (returns 401 witho
  name: Daylight API
  slug: daylight-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://daylight.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.daylight.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.daylight.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.daylight.ai
- group: company
  title: ''
  type: Blog
  url: https://daylight.ai/blog
- group: operate
  title: ''
  type: Support
  url: mailto:contact@daylight.ai
- group: start
  title: ''
  type: SignUp
  url: https://app.daylight.ai/
- group: start
  title: ''
  type: Login
  url: https://app.daylight.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://daylight.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://daylight.ai/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://daylight.ai/daylight-integrations
- group: agent
  href: https://artifacts.apis.io/daylight/mcp/daylight-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/daylight-mcp.yml
- group: auth
  href: https://artifacts.apis.io/daylight/authentication/daylight-authentication.yml
  title: ''
  type: Authentication
  url: authentication/daylight-authentication.yml
- group: auth
  href: https://artifacts.apis.io/daylight/scopes/daylight-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/daylight-scopes.yml
- group: agent
  href: https://artifacts.apis.io/daylight/well-known/daylight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/daylight-well-known.yml
- group: auth
  href: https://artifacts.apis.io/daylight/security/daylight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daylight-domain-security.yml
- group: design
  href: https://artifacts.apis.io/daylight/conformance/daylight-conformance.yml
  title: ''
  type: Conformance
  url: conformance/daylight-conformance.yml
- group: auth
  href: https://artifacts.apis.io/daylight/conformance/daylight-conformance.yml
  title: ''
  type: Compliance
  url: conformance/daylight-conformance.yml
- group: agent
  href: https://artifacts.apis.io/daylight/llms/daylight-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/daylight-llms.txt
- group: commercial
  href: https://artifacts.apis.io/daylight/terms/daylight-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daylight-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daylight/privacy/daylight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daylight-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daylight/eligibility/daylight-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daylight-eligibility.yml
created: '2026-07-17'
description: Daylight (Daylight Security) is an AI-native Managed Detection and Response (MDR) provider delivering what it calls Managed Agentic Security Services (MASS) — combining agentic AI with elite human analysts to run security operations end-to-end, from real-time threat detection through Tier 1 triage, deep Tier 3 investigations, and full incident response, 24x7x365. The platform ingests signals across endpoints, cloud, and networks, learns each customer's business context (identity platforms, HR systems, even Slack), and connects into the customer stack (AWS, Google Cloud, Microsoft 365, Snowflake, Slack, Microsoft Teams). Daylight exposes a partner API at api.daylight.ai (OAuth2 / OIDC, Bearer) plus an OAuth-protected Model Context Protocol (MCP) server so security teams can connect investigations to AI assistants such as Claude and Cursor. Daylight is SOC 2 Type II certified and ISO 27001 compliant. Founded in 2024 by Hagai Shapira and Eldad Rudich; backed by Craft Ventures,
  Bain Capital Ventures, and Maple VC ($40M raised). Added to the API Evangelist network from VC-portfolio discovery.
image: https://cdn.prod.website-files.com/6854103d33b88163dcd9a2c7/69ea1501c915392df9b01d4c_new-thumbnail.jpg
layout: provider
mcp_servers:
- description: ''
  name: Daylight MCP Server
  slug: daylight-mcp-yml
modified: '2026-07-18'
name: Daylight
nav: Providers
network: true
overview: 'Daylight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Managed Detection and Response, and MDR.


  Daylight''s developer surface includes documentation, API reference, engineering blog, support, signup flow, authentication, and 16 more developer resources.'
random_paper: 14
scopes:
- name: Daylight Scopes
  scope_count: 2
  slug: daylight-scopes
  summary_line: 2 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.63
      facet: regulatory
      mean: 15.1
      score: 32.6
      weight: 0.15
    base: 19.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daylight/daylight-2026-07-25T211450.png
security:
- kind: authentication
  name: Daylight Authentication
  slug: daylight-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Daylight Domain Security
  slug: daylight-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daylight
tags:
- Company
- Security
- Cybersecurity
- Managed Detection and Response
- MDR
- Threat Detection
- Incident Response
- AI Agents
- SOC
- MCP
website: https://daylight.ai/
---
