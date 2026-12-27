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
    mcp_registry_listing: hosted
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
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Australian address autocomplete, validation and geocoding API.
  name: Locio API
  slug: locio-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/locio/plans/locio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/locio-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/locio/authentication/locio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/locio-authentication.yml
- group: design
  href: https://artifacts.apis.io/locio/conformance/locio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/locio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/locio/llms/locio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/locio-llms.txt
- group: agent
  href: https://artifacts.apis.io/locio/mcp/locio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/locio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/locio/well-known/locio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/locio-well-known.yml
- group: other
  href: https://artifacts.apis.io/locio/hosts/locio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/locio-hosts.yml
- group: other
  href: https://artifacts.apis.io/locio/vendors/locio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/locio-vendors.yml
- group: build
  href: https://artifacts.apis.io/locio/packages/locio-packages.yml
  title: ''
  type: SDKs
  url: packages/locio-packages.yml
- group: build
  href: https://artifacts.apis.io/locio/packages/locio-packages.yml
  title: ''
  type: Packages
  url: packages/locio-packages.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.locio.com.au</code
- group: auth
  href: https://artifacts.apis.io/locio/security/locio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/locio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://locio.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://locio.com.au/docs
- group: docs
  title: ''
  type: APIReference
  url: https://locio.com.au/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://locio.com.au/guides
- group: operate
  title: ''
  type: Support
  url: https://locio.com.au/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://locio.com.au/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://locio.com.au/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://locio.com.au/pricing
- group: start
  title: ''
  type: SignUp
  url: https://locio.com.au/account/api
- group: commercial
  href: https://artifacts.apis.io/locio/terms/locio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/locio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/locio/privacy/locio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/locio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/locio/eligibility/locio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/locio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/locio/data-license/locio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/locio-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.locio.com.au/v1/openapi.json
  - status: 401
    url: https://api.locio.com.au/mcp
  reason: partner-login
  state: gated
created: '2026-10-02'
description: Locio provides an Australian address API and MCP server offering G-NAF lookup, geocoding, address autocomplete, and validation. It returns structured address fields, coordinates, and mesh block data, and supports AI agents via MCP integration. Free tier includes 10,000 lookups per month with no credit card required.
image: https://locio.com.au/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.locio.com.au.
  name: Locio MCP Server
  slug: locio-mcp-yml
modified: '2026-10-02'
name: Locio
nav: Providers
network: true
overview: 'Locio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Address, Geocoding, and MCP.


  Locio''s developer surface includes authentication, documentation, API reference, getting-started guide, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Locio Plans Pricing
  plan_count: 4
  slug: locio-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 69.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 33.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/locio/locio-2026-11-03T135027.png
security:
- kind: authentication
  name: Locio Authentication
  slug: locio-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Locio Domain Security
  slug: locio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: locio
tags:
- Company
- Address
- Geocoding
- MCP
website: https://locio.com.au/
---
