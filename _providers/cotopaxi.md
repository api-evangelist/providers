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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cotopaxi/security/cotopaxi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cotopaxi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cotopaxi.com
- group: agent
  href: https://artifacts.apis.io/cotopaxi/mcp/cotopaxi-mcp.yml
  title: Cotopaxi Storefront MCP
  type: MCPServer
  url: mcp/cotopaxi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cotopaxi/well-known/cotopaxi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cotopaxi-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cotopaxi/authentication/cotopaxi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cotopaxi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cotopaxi/scopes/cotopaxi-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cotopaxi-scopes.yml
- group: design
  href: https://artifacts.apis.io/cotopaxi/conformance/cotopaxi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cotopaxi-conformance.yml
- group: operate
  title: ''
  type: Support
  url: https://help.cotopaxi.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cotopaxi.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cotopaxi.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://account.cotopaxi.com
- group: commercial
  href: https://artifacts.apis.io/cotopaxi/terms/cotopaxi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cotopaxi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cotopaxi/privacy/cotopaxi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cotopaxi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cotopaxi/eligibility/cotopaxi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cotopaxi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cotopaxi/ai-preferences/cotopaxi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cotopaxi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cotopaxi/data-license/cotopaxi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cotopaxi-data-license.yml
created: '2026-07-17'
description: 'Cotopaxi is a Certified B Corporation outdoor gear and apparel brand (backpacks, jackets, and accessories) known for its "Do Good" mission and Gear for Good model. It sells direct-to-consumer on a Shopify storefront at cotopaxi.com. Cotopaxi publishes no first-party developer API, but its Shopify platform exposes real machine surfaces: OAuth2/OIDC customer authentication (Shopify Customer Accounts) at account.cotopaxi.com, a hosted Storefront MCP server at /api/mcp, and an authenticated Customer Account MCP API. Surfaced as a portfolio company of Forerunner Ventures.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cotopaxi.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.cotopaxi.com over HTTP; 5 tools listed.
  name: Cotopaxi Storefront MCP
  slug: cotopaxi-storefront
modified: '2026-07-18'
name: Cotopaxi
nav: Providers
network: true
overview: 'Cotopaxi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Outdoor, Apparel, and E-Commerce.


  Cotopaxi''s developer surface includes authentication, support, signup flow, and 13 more developer resources.'
random_paper: 31
scopes:
- name: Cotopaxi Scopes
  scope_count: 4
  slug: cotopaxi-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 19.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.97
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 22.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cotopaxi/cotopaxi-2026-07-25T210504.png
security:
- kind: authentication
  name: Cotopaxi Authentication
  slug: cotopaxi-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Cotopaxi Domain Security
  slug: cotopaxi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cotopaxi
tags:
- Company
- Consumer
- Outdoor
- Apparel
- E-Commerce
- Retail
- Shopify
- MCP
website: https://www.cotopaxi.com
---
