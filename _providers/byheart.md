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
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://byheart.com/pages/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.byheart.com
- group: start
  title: ''
  type: SignUp
  url: https://byheart.com/account/login
- group: start
  title: ''
  type: Login
  url: https://byheart.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://byheart.com/pages/byheart-faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byheart.com/pages/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byheart.com/pages/terms-and-conditions
- group: agent
  href: https://artifacts.apis.io/byheart/well-known/byheart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/byheart-well-known.yml
- group: auth
  href: https://artifacts.apis.io/byheart/authentication/byheart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/byheart-authentication.yml
- group: other
  href: https://artifacts.apis.io/byheart/well-known/byheart-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/byheart-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/byheart/scopes/byheart-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/byheart-scopes.yml
- group: design
  href: https://artifacts.apis.io/byheart/conformance/byheart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/byheart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/byheart/mcp/byheart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/byheart-mcp.yml
- group: auth
  href: https://artifacts.apis.io/byheart/security/byheart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byheart-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/byheart/terms/byheart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/byheart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/byheart/privacy/byheart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/byheart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/byheart/eligibility/byheart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/byheart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/byheart/ai-preferences/byheart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/byheart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/byheart/data-license/byheart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/byheart-data-license.yml
created: '2026-07-17'
description: ByHeart is a US infant-nutrition company founded in 2016 that makes Whole Nutrition Infant Formula, marketed on the promise of better science, better ingredients, and better quality. It sells direct-to-consumer through a Shopify storefront at byheart.com as well as through retail. The company ran its own clinical program and built its own manufacturing. In November 2025 ByHeart recalled all batches after Clostridium botulinum contamination linked to infant-botulism cases and paused production pending FDA clearance to resume. ByHeart is a portfolio company of D1 Capital. It publishes no first-party developer API; its only machine-discoverable surface is the Shopify Customer Account API (OpenID Connect / OAuth 2.0) advertised under its domain.
image: https://www.byheart.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at shopify.com over HTTP.
  name: ByHeart MCP Server
  slug: shopify-customer-account-mcp
modified: '2026-10-06'
name: ByHeart
nav: Providers
network: true
overview: 'ByHeart is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Infant Nutrition, Baby Formula, and Direct to Consumer.


  ByHeart''s developer surface includes engineering blog, signup flow, support, authentication, and 15 more developer resources.'
random_paper: 31
scopes:
- name: ByHeart Scopes
  scope_count: 4
  slug: byheart-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 12.1
      score: 24.3
      weight: 0.15
    base: 19.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 16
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
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/byheart/byheart-2026-08-07T162852.png
security:
- kind: authentication
  name: ByHeart Authentication
  slug: byheart-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: ByHeart Domain Security
  slug: byheart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: byheart
tags:
- Company
- Consumer
- Infant Nutrition
- Baby Formula
- Direct to Consumer
- E-Commerce
- Health
- Shopify
website: https://www.byheart.com
---
