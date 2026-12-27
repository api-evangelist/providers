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
    agentic_commerce: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Universal Commerce Protocol (UCP) shopping MCP server exposed natively by the Shopify-hosted Vivoo storefront: agent-driven catalog search, cart, and buyer-approved checkout. Checkout requires '
  name: Vivoo UCP Shopping (MCP)
  slug: vivoo-ucp-shopping-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.vivoo.io/pages/blogs
- group: company
  title: ''
  type: Website
  url: https://vivoo.io
- group: agent
  href: https://artifacts.apis.io/vivoo/mcp/vivoo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vivoo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vivoo/well-known/vivoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vivoo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vivoo/llms/vivoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vivoo-llms.txt
- group: auth
  href: https://artifacts.apis.io/vivoo/authentication/vivoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vivoo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vivoo/scopes/vivoo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vivoo-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vivoo/security/vivoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivoo-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://vivoo.io/pages/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://vivoo.io/pages/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vivoo.io/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vivoo.io/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/vivoo/terms/vivoo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vivoo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vivoo/privacy/vivoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vivoo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vivoo/eligibility/vivoo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vivoo-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vivoo/data-license/vivoo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vivoo-data-license.yml
created: '2026-07-17'
description: 'Vivoo is a wellness technology company offering science-backed, at-home urine test strips paired with a mobile app that turns results into personalized nutrition and lifestyle recommendations. Its lineup includes the 8-parameter Vivoo Wellness Test, an at-home UTI test, fertility/ovulation and vaginal pH tests, and a connected Smart Toilet. The direct-to-consumer store runs on Shopify and exposes a native agent-commerce surface: a published llms.txt/agents.md, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and a hosted UCP shopping MCP server for agent-driven catalog search, cart, and buyer-approved checkout. Backed by 500 Global and Techstars.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vivoo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.vivoo.io over HTTP; 5 tools listed.
  name: Vivoo MCP Server
  slug: vivoo-ucp-shopping
modified: '2026-10-06'
name: Vivoo
nav: Providers
network: true
overview: 'Vivoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Wellness, Consumer Health, and Nutrition.


  Vivoo''s developer surface includes engineering blog, authentication, support, and 13 more developer resources.'
random_paper: 3
scopes:
- name: Vivoo Scopes
  scope_count: 4
  slug: vivoo-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 12.1
      score: 20.6
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vivoo/vivoo-2026-09-02T170145.png
security:
- kind: authentication
  name: Vivoo Authentication
  slug: vivoo-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Vivoo Domain Security
  slug: vivoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vivoo
tags:
- Company
- Health
- Wellness
- Consumer Health
- Nutrition
- Diagnostics
- E-Commerce
- Agentic Commerce
- MCP
website: https://vivoo.io
---
