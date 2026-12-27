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
    agentic_access: true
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 1
  name: Source Beauty Agentic Access
  operation_count: 5
  slug: source-beauty-agentic-access
  summary_line: 5 operations · 1 human-in-the-loop
api_count: 0
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/source-beauty/security/source-beauty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/source-beauty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcebeauty.com
- group: start
  title: ''
  type: SignUp
  url: https://sourcebeauty.com/account/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcebeauty.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcebeauty.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/source-beauty/mcp/source-beauty-mcp.yml
  title: Source Beauty UCP Shopping MCP
  type: MCPServer
  url: mcp/source-beauty-mcp.yml
- group: agent
  href: https://artifacts.apis.io/source-beauty/llms/source-beauty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/source-beauty-llms.txt
- group: agent
  href: https://artifacts.apis.io/source-beauty/well-known/source-beauty-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/source-beauty-well-known.yml
- group: auth
  href: https://artifacts.apis.io/source-beauty/authentication/source-beauty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/source-beauty-authentication.yml
- group: auth
  href: https://artifacts.apis.io/source-beauty/scopes/source-beauty-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/source-beauty-scopes.yml
- group: agent
  href: https://artifacts.apis.io/source-beauty/agentic-access/source-beauty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/source-beauty-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/source-beauty/terms/source-beauty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/source-beauty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/source-beauty/privacy/source-beauty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/source-beauty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/source-beauty/eligibility/source-beauty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/source-beauty-eligibility.yml
created: '2026-07-17'
description: Source Beauty is an online beauty and wellbeing marketplace serving Egypt, selling skincare, makeup, fragrance, hair care, body care, K-beauty and wellness/supplement products from hundreds of local Egyptian and international brands. The consumer-facing storefront (sourcebeauty.com) offers curated brand pages, bundles and gift sets, promotional offers, bilingual English/Arabic shopping, and free shipping on qualifying orders. Source Beauty is a 500 Global portfolio company. As of this enrichment pass the company operates a direct-to-consumer e-commerce website only and publishes no public developer program, API, SDKs, or technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/source-beauty.png
layout: provider
mcp_servers:
- description: Remote MCP server at sourcebeauty.com over HTTP; 5 tools listed.
  name: Source Beauty UCP Shopping MCP
  slug: source-beauty-ucp-shopping
modified: '2026-07-21'
name: Source Beauty
nav: Providers
network: true
overview: 'Source Beauty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, E-Commerce, and Retail.


  Source Beauty''s developer surface includes signup flow, authentication, and 12 more developer resources.'
random_paper: 32
scopes:
- name: Source Beauty Scopes
  scope_count: 4
  slug: source-beauty-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.04
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 17.0
  provenance:
    agentic_access: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/source-beauty/source-beauty-2026-09-02T160253.png
security:
- kind: authentication
  name: Source Beauty Authentication
  slug: source-beauty-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Source Beauty Domain Security
  slug: source-beauty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: source-beauty
tags:
- Company
- Beauty
- Cosmetics
- E-Commerce
- Retail
- Marketplace
- Wellness
- Egypt
- Skincare
- Consumer
website: https://sourcebeauty.com
---
