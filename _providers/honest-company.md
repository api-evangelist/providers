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
    agent_skills: documented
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Agent-native commerce surface for the honest.com Shopify storefront. Exposes a live Universal Commerce Protocol (UCP) shopping MCP endpoint for catalog search, cart, and buyer-approved checkout, plus '
  name: Honest Storefront Agent Commerce (UCP)
  slug: honest-storefront-agent-commerce-ucp
- description: honest.com authenticates shoppers through the Shopify Customer Account API, an OAuth2 / OpenID Connect provider. Discovery is published at /.well-known/openid-configuration and /.well-known/oauth-auth
  name: Shopify Customer Account API (OAuth2 / OIDC)
  slug: shopify-customer-account-api-oauth2-oidc
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://honest.com
- group: start
  title: ''
  type: SignUp
  url: https://honest.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://support.honest.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://honest.com/blogs/archive
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://honest.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://honest.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/honest-company/mcp/honest-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/honest-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/honest-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/honest-company/llms/honest-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/honest-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/honest-company/well-known/honest-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/honest-company-well-known.yml
- group: auth
  href: https://artifacts.apis.io/honest-company/authentication/honest-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/honest-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/honest-company/scopes/honest-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/honest-company-scopes.yml
- group: design
  href: https://artifacts.apis.io/honest-company/conformance/honest-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/honest-company-conformance.yml
- group: auth
  href: https://artifacts.apis.io/honest-company/security/honest-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honest-company-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/honest-company/terms/honest-company-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/honest-company-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/honest-company/privacy/honest-company-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/honest-company-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/honest-company/eligibility/honest-company-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/honest-company-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/honest-company/ai-preferences/honest-company-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/honest-company-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/honest-company/data-license/honest-company-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/honest-company-data-license.yml
created: '2026-07-17'
description: 'The Honest Company is a consumer-products brand founded in 2011 and headquartered in Los Angeles, offering baby care, personal care, beauty, and household cleaning products built around its "Honest Standard" of ingredient transparency. Its direct-to-consumer storefront at honest.com runs on Shopify and exposes a modern agent-native commerce surface: a published /agents.md and /llms.txt, an /.well-known/ucp Universal Commerce Protocol merchant profile, a live UCP shopping MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout, and Shopify Customer Account API OAuth2/OIDC discovery documents. This profile was surfaced as a General Catalyst portfolio company and enriched by the API Evangelist pipeline from the store''s public agent and discovery surfaces.'
image: https://honest.com/cdn/shop/files/favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at honest.com over HTTP; 5 tools listed.
  name: Honest Company MCP Server
  slug: honest-company-ucp-shopping
modified: '2026-07-19'
name: Honest Company
nav: Providers
network: true
overview: 'Honest Company is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Goods, E-Commerce, Retail, and Baby Care.


  Honest Company''s developer surface includes signup flow, support, engineering blog, authentication, and 15 more developer resources.'
random_paper: 21
scopes:
- name: Honest Company Scopes
  scope_count: 4
  slug: honest-company-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 23.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.6
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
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
screenshot: https://apis.io/screenshots/honest-company/honest-company-2026-08-07T170253.png
security:
- kind: authentication
  name: Honest Company Authentication
  slug: honest-company-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Honest Company Domain Security
  slug: honest-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: honest-company
tags:
- Company
- Consumer Goods
- E-Commerce
- Retail
- Baby Care
- Personal Care
- Beauty
- Shopify
- Agentic Commerce
- MCP
- Universal Commerce Protocol
website: https://honest.com
---
