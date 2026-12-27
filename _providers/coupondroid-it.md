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
    markdown_negotiation: na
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
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coupondroid Italia Agentic Access
  operation_count: 9
  slug: coupondroid-it-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.it
  baseurl_source: declared
  description: The A2a API from Coupondroid Italia — 1 operation(s) for a2a.
  name: Coupondroid Italia A2a API
  slug: coupondroid-it-a2a-api
- baseURL: https://coupondroid.it
  baseurl_source: declared
  description: The Auth.md API from Coupondroid Italia — 1 operation(s) for auth.md.
  name: Coupondroid Italia Auth.md API
  slug: coupondroid-it-auth-md-api
- baseURL: https://coupondroid.it
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid Italia — 1 operation(s) for llms.txt.
  name: Coupondroid Italia Llms.txt API
  slug: coupondroid-it-llms-txt-api
- baseURL: https://coupondroid.it
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid Italia — 3 operation(s) for mcp.
  name: Coupondroid Italia MCP API
  slug: coupondroid-it-mcp-api
- baseURL: https://coupondroid.it
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid Italia — 3 operation(s) for .well known.
  name: Coupondroid Italia .well Known API
  slug: coupondroid-it-well-known-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-it/capabilities/coupondroid-it-capability-edges.yml
  title: Coupondroid Italia Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-it-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-it/vocabulary/coupondroid-it-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-it-vocabulary.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://coupondroid.it/mcp/public
- group: agent
  href: https://artifacts.apis.io/coupondroid-it/agentic-access/coupondroid-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-it-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-it/rate-limits/coupondroid-it-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-it-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-it/rules/coupondroid-it-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-it-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-it/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-it/conventions/coupondroid-it-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-it-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-it/errors/coupondroid-it-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-it-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-it/conformance/coupondroid-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-it-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-it/overlays/coupondroid-it-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-it-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-it/llms/coupondroid-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-it-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-it/a2a/coupondroid-it-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-it-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-it/mcp/coupondroid-it-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-it-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-it/well-known/coupondroid-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-it/hosts/coupondroid-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-it/vendors/coupondroid-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-it/scopes/coupondroid-it-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-it-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-it/authentication/coupondroid-it-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-it-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-it/security/coupondroid-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.it/
- group: company
  title: ''
  type: AboutUs
  url: https://coupondroid.it/corp/chi-siamo
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.it/contatti
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.it/corp/termini-e-condizioni
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.it/corp/privacy
- group: other
  title: ''
  type: CookiePolicy
  url: https://coupondroid.it/corp/cookie-policy
- group: commercial
  href: https://artifacts.apis.io/coupondroid-it/terms/coupondroid-it-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-it-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-it/privacy/coupondroid-it-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-it-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-it/eligibility/coupondroid-it-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-it-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-it/ai-preferences/coupondroid-it-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-it-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-it/data-license/coupondroid-it-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-it-data-license.yml
created: '2026-11-04'
description: 'Coupondroid Italia (coupondroid.it) is an Italian coupon and deals website that publishes discount codes, coupons and offers for online shops in Italy, verified daily by its team; codes are revealed on each store page and purchases through its links may earn an affiliate commission. The Coupondroid brand belongs to OhMyLabs S.L., which operates the site and sister country sites. It exposes read-only machine interfaces for agents: a public, unauthenticated MCP server at /mcp/public, an A2A endpoint, an llms.txt index and an OpenAPI description of these agent APIs.'
examples:
- key_count: 3
  name: Coupondroid Italia Mcp Public Tools List
  slug: coupondroid-it-mcp-public-tools-list
image: https://static.coupondroid.it/logo/coupondroid_logo_400.webp
layout: provider
mcp_servers:
- description: ''
  name: Coupondroid Italia MCP Server
  slug: public
modified: '2026-11-04'
name: Coupondroid Italia
nav: Providers
network: true
overview: 'Coupondroid Italia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Discount Codes, Deals, and E-Commerce.


  The Coupondroid Italia catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid Italia''s developer surface includes authentication, support, and 29 more developer resources.'
plans:
- name: Coupondroid Italia Plans Pricing
  plan_count: 0
  slug: coupondroid-it-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 1
  name: Coupondroid Italia Rate Limits
  slug: coupondroid-it-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid Italia API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-it-rules
scopes:
- name: Coupondroid Italia Scopes
  scope_count: 3
  slug: coupondroid-it-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.74
  coverage:
    artifact_dirs: 32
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
    - italy
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  previous_composite: 39.7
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Coupondroid Italia Authentication
  slug: coupondroid-it-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Coupondroid Italia Domain Security
  slug: coupondroid-it-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-it-find-coupons
  url: https://artifacts.apis.io/coupondroid-it/skills/coupondroid-it-find-coupons.md
slug: coupondroid-it
tags:
- Company
- Coupons
- Discount Codes
- Deals
- E-Commerce
- Affiliate Marketing
- Italy
- MCP
website: https://coupondroid.it/
---
