---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coupondroid Chile Agentic Access
  operation_count: 9
  slug: coupondroid-cl-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.cl
  baseurl_source: declared
  description: The A2a API from Coupondroid Chile — 1 operation(s) for a2a.
  name: Coupondroid Chile A2a API
  slug: coupondroid-cl-a2a-api
- baseURL: https://coupondroid.cl
  baseurl_source: declared
  description: The Auth.md API from Coupondroid Chile — 1 operation(s) for auth.md.
  name: Coupondroid Chile Auth.md API
  slug: coupondroid-cl-auth-md-api
- baseURL: https://coupondroid.cl
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid Chile — 1 operation(s) for llms.txt.
  name: Coupondroid Chile Llms.txt API
  slug: coupondroid-cl-llms-txt-api
- baseURL: https://coupondroid.cl
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid Chile — 3 operation(s) for mcp.
  name: Coupondroid Chile MCP API
  slug: coupondroid-cl-mcp-api
- baseURL: https://coupondroid.cl
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid Chile — 3 operation(s) for .well known.
  name: Coupondroid Chile .well Known API
  slug: coupondroid-cl-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/capabilities/coupondroid-cl-capability-edges.yml
  title: Coupondroid Chile Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-cl-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/vocabulary/coupondroid-cl-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-cl-vocabulary.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://coupondroid.cl/mcp/public
- group: agent
  href: https://artifacts.apis.io/coupondroid-cl/agentic-access/coupondroid-cl-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-cl-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-cl/rate-limits/coupondroid-cl-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-cl-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/rules/coupondroid-cl-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-cl-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-cl/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/conventions/coupondroid-cl-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-cl-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/errors/coupondroid-cl-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-cl-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/errors/coupondroid-cl-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-cl-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-cl/conformance/coupondroid-cl-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-cl-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/overlays/coupondroid-cl-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-cl-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-cl/llms/coupondroid-cl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-cl-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/a2a/coupondroid-cl-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-cl-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-cl/mcp/coupondroid-cl-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-cl-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-cl/well-known/coupondroid-cl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-cl-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/hosts/coupondroid-cl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-cl-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/vendors/coupondroid-cl-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-cl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-cl/scopes/coupondroid-cl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-cl-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-cl/authentication/coupondroid-cl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-cl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-cl/security/coupondroid-cl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-cl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.cl/
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.cl/contacto
- group: company
  title: ''
  type: AboutUs
  url: https://coupondroid.cl/corp/ayudando-a-chile
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.cl/corp/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.cl/corp/politica-de-privacidad
- group: other
  title: ''
  type: CookiePolicy
  url: https://coupondroid.cl/corp/cookies
- group: commercial
  href: https://artifacts.apis.io/coupondroid-cl/terms/coupondroid-cl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-cl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/privacy/coupondroid-cl-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-cl-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-cl/eligibility/coupondroid-cl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-cl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-cl/ai-preferences/coupondroid-cl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-cl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-cl/data-license/coupondroid-cl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-cl-data-license.yml
created: '2026-11-04'
description: Coupondroid Chile (coupondroid.cl) is a Spanish-language coupon and deals website for shoppers in Chile, publishing verified discount codes, promo codes and offers for online stores such as Falabella, Paris, Ripley, Amazon, LATAM Airlines and Mercado Libre, organised by store and by category, with prices in CLP. Coupon codes are revealed on the website and the site may earn an affiliate commission on purchases. It is one of the Coupondroid national sites (alongside coupondroid.com, .es, .mx, .de, .fr and .it) and advertises a public, read-only MCP server and agent interfaces for querying stores, live coupons, categories and events.
image: https://static.coupondroid.cl/logo/coupondroid_logo.webp
layout: provider
mcp_servers:
- description: ''
  name: Coupondroid Chile MCP Server
  slug: public
modified: '2026-11-04'
name: Coupondroid Chile
nav: Providers
network: true
overview: 'Coupondroid Chile publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Deals, Discounts, and E-Commerce.


  The Coupondroid Chile catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid Chile''s developer surface includes authentication, support, and 30 more developer resources.'
plans:
- name: Coupondroid Chile Plans Pricing
  plan_count: 0
  slug: coupondroid-cl-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Coupondroid Chile Rate Limits
  slug: coupondroid-cl-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid Chile API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-cl-rules
scopes:
- name: Coupondroid Chile Scopes
  scope_count: 3
  slug: coupondroid-cl-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 39.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.9
  coverage:
    artifact_dirs: 31
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 48.9
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - chile
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 39.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coupondroid Chile Authentication
  slug: coupondroid-cl-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Coupondroid Chile Domain Security
  slug: coupondroid-cl-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-cl-find-coupons
  url: https://artifacts.apis.io/coupondroid-cl/skills/coupondroid-cl-find-coupons.md
slug: coupondroid-cl
tags:
- Company
- Coupons
- Deals
- Discounts
- E-Commerce
- Affiliate Marketing
- Retail
- Chile
- MCP
website: https://coupondroid.cl/
---
