---
access_model:
  confidence: medium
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RichAPI Backend API providing data enrichment and MCP endpoints.
  name: RichAPI Backend API
  slug: richapi-backend-api
artifact_total: 6
common:
- group: operate
  title: ''
  type: Support
  url: https://help.richapi.ai/en/
- group: commercial
  href: https://artifacts.apis.io/richapi/plans/richapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/richapi-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://richapi.ai/security
- group: auth
  href: https://artifacts.apis.io/richapi/authentication/richapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/richapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/richapi/conformance/richapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/richapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/richapi/llms/richapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/richapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/richapi/mcp/richapi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/richapi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/richapi/well-known/richapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/richapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/richapi/hosts/richapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/richapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/richapi/vendors/richapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/richapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/richapi/packages/richapi-packages.yml
  title: ''
  type: SDKs
  url: packages/richapi-packages.yml
- group: build
  href: https://artifacts.apis.io/richapi/packages/richapi-packages.yml
  title: ''
  type: Packages
  url: packages/richapi-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.richapi.ai
- group: auth
  title: ''
  type: Security
  url: https://richapi.ai/security
- group: start
  title: ''
  type: Login
  url: https://app.richapi.ai/auth/sign-in
- group: docs
  title: ''
  type: APIReference
  url: https://richapi.ai/developers
- group: auth
  href: https://artifacts.apis.io/richapi/security/richapi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/richapi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/richapi/security/richapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/richapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://richapi.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://app.richapi.ai/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.richapi.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://richapi.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://richapi.ai/blog
- group: other
  href: https://artifacts.apis.io/richapi/compliance/richapi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/richapi-compliance.yml
created: '2026-10-02'
description: RichAPI provides a B2B data enrichment platform and Managed Customer Platform (MCP) that aggregates over 65 GTM data endpoints across categories such as company enrichment, contact finding, social signals, and webscraping. With a single API key and credit pool, developers can integrate live contact, company, and signal data into applications, CRMs, and AI assistants. The service offers a free tier with 25 credits, flexible pricing, and extensive documentation for quick onboarding.
image: https://richapi.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.richapi.ai.
  name: RichAPI MCP Server
  slug: richapi-mcp-yml
modified: '2026-10-02'
name: RichAPI
nav: Providers
network: true
overview: 'RichAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Enrichment, B2B, and MCP.


  RichAPI''s developer surface includes support, authentication, API reference, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: RichAPI Plans Pricing
  plan_count: 5
  slug: richapi-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 15.1
      score: 21.5
      weight: 0.15
    base: 34.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.49
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 66.7
    operational_transparency: 23.8
  previous_composite: 35.5
  provenance:
    conformance: first-party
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
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/richapi/richapi-2026-10-11T125234.png
security:
- kind: authentication
  name: RichAPI Authentication
  slug: richapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RichAPI Domain Security
  slug: richapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RichAPI Trust Center
  slug: richapi-trust-center
  summary_line: SOC 2, GDPR
slug: richapi
tags:
- Company
- Data Enrichment
- B2B
- MCP
website: https://richapi.ai/
---
