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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://tincan.kids/
- group: operate
  title: ''
  type: Support
  url: https://faq.tincan.com/
- group: company
  title: ''
  type: Blog
  url: https://tincan.kids/blogs/news
- group: start
  title: ''
  type: Login
  url: https://tincan.kids/account/login
- group: commercial
  title: ''
  type: Pricing
  url: https://tincan.kids/products/tin-can
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tincan.kids/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tincan.kids/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/tin-can/mcp/tin-can-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tin-can-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tin-can/llms/tin-can-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tin-can-llms.txt
- group: agent
  href: https://artifacts.apis.io/tin-can/well-known/tin-can-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tin-can-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tin-can/scopes/tin-can-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tin-can-scopes.yml
- group: auth
  href: https://artifacts.apis.io/tin-can/authentication/tin-can-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tin-can-authentication.yml
- group: design
  href: https://artifacts.apis.io/tin-can/conformance/tin-can-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tin-can-conformance.yml
- group: auth
  href: https://artifacts.apis.io/tin-can/security/tin-can-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tin-can-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tin-can/terms/tin-can-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tin-can-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tin-can/privacy/tin-can-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tin-can-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tin-can/eligibility/tin-can-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tin-can-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tin-can/ai-preferences/tin-can-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tin-can-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tin-can/data-license/tin-can-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tin-can-data-license.yml
created: '2026-07-17'
description: Tin Can is a Seattle-based consumer hardware company behind a screen-free, landline-style Wi-Fi phone for kids — no apps, texting, or games, just voice calls with contacts that parents approve through a companion mobile app, with free unlimited calling between Tin Can devices. Backed by Greylock (which led a $12M round in 2025, bringing total funding to roughly $15.5M). Tin Can publishes no first-party developer API; its agent-facing surface is the Shopify-hosted storefront, which exposes a live MCP server, a UCP merchant profile, an llms.txt, and Shopify Customer Accounts OIDC on the tincan.kids domain.
image: https://tincan.kids/cdn/shop/files/tinothy-icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at tincan.kids over HTTP; 5 tools listed.
  name: Tin Can MCP Server
  slug: tin-can-storefront
modified: '2026-07-21'
name: Tin Can
nav: Providers
network: true
overview: 'Tin Can is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Hardware, Telecommunications, and Voice.


  Tin Can''s developer surface includes support, engineering blog, pricing, authentication, and 15 more developer resources.'
random_paper: 2
scopes:
- name: Tin Can Scopes
  scope_count: 4
  slug: tin-can-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 20.4
      score: 25.9
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.78
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tin-can/tin-can-2026-09-02T163811.png
security:
- kind: authentication
  name: Tin Can Authentication
  slug: tin-can-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Tin Can Domain Security
  slug: tin-can-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tin-can
tags:
- Company
- Consumer
- Hardware
- Telecommunications
- Voice
- Kids
- Phone
website: https://tincan.kids/
---
