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
  name: Coupondroid México Agentic Access
  operation_count: 9
  slug: coupondroid-mx-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.mx
  baseurl_source: declared
  description: The A2a API from Coupondroid México — 1 operation(s) for a2a.
  name: Coupondroid México A2a API
  slug: coupondroid-mx-a2a-api
- baseURL: https://coupondroid.mx
  baseurl_source: declared
  description: The Auth.md API from Coupondroid México — 1 operation(s) for auth.md.
  name: Coupondroid México Auth.md API
  slug: coupondroid-mx-auth-md-api
- baseURL: https://coupondroid.mx
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid México — 1 operation(s) for llms.txt.
  name: Coupondroid México Llms.txt API
  slug: coupondroid-mx-llms-txt-api
- baseURL: https://coupondroid.mx
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid México — 3 operation(s) for mcp.
  name: Coupondroid México MCP API
  slug: coupondroid-mx-mcp-api
- baseURL: https://coupondroid.mx
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid México — 3 operation(s) for .well known.
  name: Coupondroid México .well Known API
  slug: coupondroid-mx-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/capabilities/coupondroid-mx-capability-edges.yml
  title: Coupondroid México Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-mx-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/vocabulary/coupondroid-mx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-mx-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-mx/agentic-access/coupondroid-mx-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-mx-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-mx/rate-limits/coupondroid-mx-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-mx-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/rules/coupondroid-mx-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-mx-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-mx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/conventions/coupondroid-mx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-mx-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/errors/coupondroid-mx-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-mx-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/errors/coupondroid-mx-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-mx-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-mx/conformance/coupondroid-mx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-mx-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/overlays/coupondroid-mx-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-mx-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-mx/llms/coupondroid-mx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-mx-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/a2a/coupondroid-mx-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-mx-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-mx/mcp/coupondroid-mx-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-mx-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-mx/mcp/coupondroid-mx-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coupondroid-mx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-mx/well-known/coupondroid-mx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-mx-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/hosts/coupondroid-mx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-mx-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/vendors/coupondroid-mx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-mx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-mx/scopes/coupondroid-mx-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-mx-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-mx/authentication/coupondroid-mx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-mx-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-mx/security/coupondroid-mx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-mx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.mx/
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.mx/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.mx/corp/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.mx/corp/aviso-de-privacidad
- group: agent
  title: ''
  type: LLMsTxt
  url: https://coupondroid.mx/llms.txt
- group: commercial
  href: https://artifacts.apis.io/coupondroid-mx/terms/coupondroid-mx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-mx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/privacy/coupondroid-mx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-mx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-mx/eligibility/coupondroid-mx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-mx-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-mx/ai-preferences/coupondroid-mx-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-mx-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-mx/data-license/coupondroid-mx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-mx-data-license.yml
created: '2026-11-04'
description: Coupondroid México (coupondroid.mx) is a Spanish-language coupon and deals website for Mexico that publishes verified discount codes, coupons and promotions for online stores such as Amazon México, Mercado Libre, Liverpool, Walmart, Coppel and Shein, organized by store and by category. It is part of the Coupondroid network of country sites (.com, .es, .de, .fr, .it, .cl) and its site exposes WebMCP tools backed by a public MCP path; it was surfaced through the MCP registry.
image: https://static.coupondroid.mx/logo/coupondroid_logo_mx.webp
layout: provider
mcp_servers:
- description: Remote MCP server at coupondroid.mx over streamable HTTP; 6 tools listed.
  name: Coupondroid México MCP Server
  slug: mx-coupondroid-public
modified: '2026-11-04'
name: Coupondroid México
nav: Providers
network: true
overview: 'Coupondroid México publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Discounts, Deals, and E-Commerce.


  The Coupondroid México catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid México''s developer surface includes authentication, support, and 29 more developer resources.'
plans:
- name: Coupondroid México Plans Pricing
  plan_count: 0
  slug: coupondroid-mx-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 1
  name: Coupondroid México Rate Limits
  slug: coupondroid-mx-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid México API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-mx-rules
scopes:
- name: Coupondroid México Scopes
  scope_count: 3
  slug: coupondroid-mx-scopes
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
    - mexico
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
  name: Coupondroid México Authentication
  slug: coupondroid-mx-authentication
  summary_line: none/oauth2 · 2 schemes
- kind: domain-security
  name: Coupondroid México Domain Security
  slug: coupondroid-mx-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-mx-find-coupons
  url: https://artifacts.apis.io/coupondroid-mx/skills/coupondroid-mx-find-coupons.md
slug: coupondroid-mx
tags:
- Company
- Coupons
- Discounts
- Deals
- E-Commerce
- Mexico
- Affiliate Marketing
- MCP
website: https://coupondroid.mx/
---
