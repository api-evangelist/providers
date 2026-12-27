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
- description: 'Agent-facing commerce surface for the True & Co Shopify storefront: a hosted Universal Commerce Protocol (UCP) MCP endpoint for catalog search, cart, and checkout, backed by Shopify Customer Account O'
  name: True & Co UCP Agent Commerce
  slug: true-co-ucp-agent-commerce
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.trueandco.com/
- group: agent
  href: https://artifacts.apis.io/true-and-co/mcp/true-and-co-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/true-and-co-mcp.yml
- group: agent
  href: https://artifacts.apis.io/true-and-co/well-known/true-and-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/true-and-co-well-known.yml
- group: auth
  href: https://artifacts.apis.io/true-and-co/scopes/true-and-co-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/true-and-co-scopes.yml
- group: auth
  href: https://artifacts.apis.io/true-and-co/authentication/true-and-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/true-and-co-authentication.yml
- group: auth
  href: https://artifacts.apis.io/true-and-co/security/true-and-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true-and-co-domain-security.yml
- group: design
  href: https://artifacts.apis.io/true-and-co/conventions/true-and-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/true-and-co-conventions.yml
- group: agent
  href: https://artifacts.apis.io/true-and-co/llms/true-and-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/true-and-co-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trueandco.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trueandco.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/true-and-co/terms/true-and-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/true-and-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/true-and-co/privacy/true-and-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/true-and-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/true-and-co/eligibility/true-and-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/true-and-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/true-and-co/ai-preferences/true-and-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/true-and-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/true-and-co/data-license/true-and-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/true-and-co-data-license.yml
created: '2026-07-17'
description: 'True & Co is a direct-to-consumer women''s intimates and lingerie brand, originally venture-backed (Cowboy Ventures, Uncork Capital) and now operating under PVH Corp. It sells bras, underwear, and loungewear online through a Shopify-hosted storefront at trueandco.com. The store exposes no traditional developer API, but it does expose a modern agent-commerce surface: a hosted Universal Commerce Protocol (UCP) MCP endpoint for catalog, cart, and checkout, Shopify Customer Account OAuth 2.0 / OIDC for buyer identity, a public read-only storefront JSON surface, and an agent-facing llms.txt / agents.md.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/true-and-co.png
layout: provider
modified: '2026-07-21'
name: True & Co
nav: Providers
network: true
overview: 'True & Co is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Retail, E-Commerce, and Apparel.


  True & Co''s developer surface includes authentication and 14 more developer resources.'
random_paper: 15
scopes:
- name: True & Co Scopes
  scope_count: 4
  slug: true-and-co-scopes
  summary_line: 4 scopes · authorization_code (PKCE, S256)/refresh_token/urn:ietf:params:oauth:grant-type:jwt-bearer
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 15.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 17.6
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/true-and-co/true-and-co-2026-09-02T164331.png
security:
- kind: authentication
  name: True & Co Authentication
  slug: true-and-co-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: True & Co Domain Security
  slug: true-and-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: true-and-co
tags:
- Company
- Consumer
- Retail
- E-Commerce
- Apparel
- Intimates
- Agentic Commerce
- Shopify
- MCP
website: https://www.trueandco.com/
---
