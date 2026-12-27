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
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent-driven commerce surface for the Rouje storefront, implementing the Universal Commerce Protocol (UCP) over MCP: catalog search, cart, checkout, fulfillment, and order tools, with a buyer-approval'
  name: Rouje Agentic Commerce (UCP / MCP)
  slug: rouje-agentic-commerce-ucp-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://int.rouje.com/
- group: agent
  href: https://artifacts.apis.io/rouje/well-known/rouje-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rouje-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rouje/mcp/rouje-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rouje-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rouje/llms/rouje-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rouje-llms.txt
- group: auth
  href: https://artifacts.apis.io/rouje/authentication/rouje-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rouje-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rouje/scopes/rouje-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rouje-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://www.rouje.com/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/rouje/conformance/rouje-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rouje-conformance.yml
- group: design
  href: https://artifacts.apis.io/rouje/conventions/rouje-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rouje-conventions.yml
- group: auth
  href: https://artifacts.apis.io/rouje/security/rouje-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rouje-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rouje.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rouje.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/rouje/terms/rouje-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rouje-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rouje/privacy/rouje-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rouje-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rouje/eligibility/rouje-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rouje-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rouje/data-license/rouje-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rouje-data-license.yml
created: '2026-07-17'
description: 'Rouje is a Parisian ready-to-wear and beauty brand founded by Jeanne Damas, selling feminine ready-to-wear, shoes, accessories, and the "Les Filles en Rouje" makeup and skincare line direct-to-consumer online and through boutiques across France. Rouje has no first-party developer API, but its Shopify-hosted storefront exposes a native agent-commerce surface: a Universal Commerce Protocol (UCP) MCP endpoint for agent-driven shopping and checkout, a published llms.txt / agents.md with explicit agent instructions, Shopify Customer Account API OpenID Connect discovery, and public read-only product/collection JSON endpoints. Surfaced as a portfolio company of Partech.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rouje.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.rouje.com over HTTP; 5 tools listed.
  name: Rouje MCP Server
  slug: rouje-ucp-shopping
modified: '2026-07-21'
name: Rouje
nav: Providers
network: true
overview: 'Rouje is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Beauty, and Retail.


  Rouje''s developer surface includes authentication and 15 more developer resources.'
random_paper: 29
scopes:
- name: Rouje Scopes
  scope_count: 4
  slug: rouje-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 17.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rouje/rouje-2026-09-02T154138.png
security:
- kind: authentication
  name: Rouje Authentication
  slug: rouje-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Rouje Domain Security
  slug: rouje-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rouje
tags:
- Company
- Consumer
- Fashion
- Beauty
- Retail
- E-Commerce
- Shopify
- Agentic Commerce
- Paris
website: https://int.rouje.com/
---
