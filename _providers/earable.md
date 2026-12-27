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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://frenzband.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shopify.dev
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frenzband.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frenzband.com/policies/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://frenzband.com/pages/blogs
- group: start
  title: ''
  type: GettingStarted
  url: https://frenzband.com/pages/how-it-works
- group: start
  title: ''
  type: SignUp
  url: https://account.frenzband.com/
- group: agent
  href: https://artifacts.apis.io/earable/mcp/earable-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/earable-mcp.yml
- group: agent
  href: https://artifacts.apis.io/earable/well-known/earable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/earable-well-known.yml
- group: agent
  href: https://artifacts.apis.io/earable/llms/earable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/earable-llms.txt
- group: auth
  href: https://artifacts.apis.io/earable/authentication/earable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/earable-authentication.yml
- group: auth
  href: https://artifacts.apis.io/earable/scopes/earable-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/earable-scopes.yml
- group: auth
  href: https://artifacts.apis.io/earable/security/earable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/earable-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/earable/terms/earable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/earable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/earable/privacy/earable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/earable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/earable/eligibility/earable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/earable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/earable/ai-preferences/earable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/earable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/earable/data-license/earable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/earable-data-license.yml
created: '2026-07-17'
description: 'Earable Neuroscience is the maker of FRENZ Brainband, marketed as the world''s first AI sleep-tech wearable that tracks and stimulates brain activity through bone-conduction speakers to promote better sleep. The company''s public surface is the frenzband.com direct-to-consumer storefront, built on Shopify. It has no first-party developer API; its machine-readable surface is entirely Shopify-platform provided: an OIDC/OAuth2 Customer Account API advertised at /.well-known/openid-configuration (account.frenzband.com), a Universal Commerce Protocol (UCP) profile at /.well-known/ucp, published agent instructions at /llms.txt, and a hosted agent-commerce MCP endpoint for buyer-approved checkout. Added to the API Evangelist network as a 500 Global portfolio lead and enriched from its live public storefront surface.'
image: https://frenzband.com/cdn/shop/t/64/assets/webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at frenz-official.myshopify.com over HTTP; 5 tools listed.
  name: Earable MCP Server
  slug: earable-frenz-ucp
modified: '2026-07-18'
name: Earable
nav: Providers
network: true
overview: 'Earable is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Sleep Technology, Neuroscience, and Health.


  Earable''s developer surface includes engineering blog, getting-started guide, signup flow, authentication, and 14 more developer resources.'
random_paper: 36
scopes:
- name: Earable Scopes
  scope_count: 4
  slug: earable-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 12.1
      score: 19.7
      weight: 0.15
    base: 21.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 22.5
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 19.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/earable/earable-2026-07-25T212636.png
security:
- kind: authentication
  name: Earable Authentication
  slug: earable-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Earable Domain Security
  slug: earable-domain-security
  summary_line: TLSv1.3 · HSTS
slug: earable
tags:
- Company
- Wearables
- Sleep Technology
- Neuroscience
- Health
- Consumer Electronics
- Agentic Commerce
- Shopify
website: https://frenzband.com
---
