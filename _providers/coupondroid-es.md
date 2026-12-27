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
  name: Coupondroid España Agentic Access
  operation_count: 9
  slug: coupondroid-es-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.es
  baseurl_source: declared
  description: The A2a API from Coupondroid España — 1 operation(s) for a2a.
  name: Coupondroid España A2a API
  slug: coupondroid-es-a2a-api
- baseURL: https://coupondroid.es
  baseurl_source: declared
  description: The Auth.md API from Coupondroid España — 1 operation(s) for auth.md.
  name: Coupondroid España Auth.md API
  slug: coupondroid-es-auth-md-api
- baseURL: https://coupondroid.es
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid España — 1 operation(s) for llms.txt.
  name: Coupondroid España Llms.txt API
  slug: coupondroid-es-llms-txt-api
- baseURL: https://coupondroid.es
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid España — 3 operation(s) for mcp.
  name: Coupondroid España MCP API
  slug: coupondroid-es-mcp-api
- baseURL: https://coupondroid.es
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid España — 3 operation(s) for .well known.
  name: Coupondroid España .well Known API
  slug: coupondroid-es-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-es/capabilities/coupondroid-es-capability-edges.yml
  title: Coupondroid España Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-es-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/vocabulary/coupondroid-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-es/agentic-access/coupondroid-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-es-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-es/rate-limits/coupondroid-es-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-es-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/rules/coupondroid-es-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-es-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/conventions/coupondroid-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/errors/coupondroid-es-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-es-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/errors/coupondroid-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-es/conformance/coupondroid-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-es-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-es/overlays/coupondroid-es-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-es-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-es/llms/coupondroid-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-es-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-es/a2a/coupondroid-es-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-es-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-es/mcp/coupondroid-es-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-es-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-es/mcp/coupondroid-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coupondroid-es-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-es/well-known/coupondroid-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-es/hosts/coupondroid-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-es/vendors/coupondroid-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-es-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-es/scopes/coupondroid-es-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-es-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-es/authentication/coupondroid-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-es-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-es/security/coupondroid-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.es/
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.es/contacto
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.es/corp/terminos-y-condiciones
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.es/corp/politica-de-privacidad
- group: commercial
  href: https://artifacts.apis.io/coupondroid-es/terms/coupondroid-es-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-es-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-es/privacy/coupondroid-es-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-es-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-es/eligibility/coupondroid-es-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-es-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-es/ai-preferences/coupondroid-es-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-es-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-es/data-license/coupondroid-es-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-es-data-license.yml
created: '2026-11-04'
description: 'Coupondroid España (coupondroid.es) is a Spanish-language coupon and deals website that publishes verified discount codes, coupons and online offers for major shops in Spain such as Amazon, AliExpress, El Corte Inglés, Zara, Decathlon and PCComponentes, organised by shop, category and shopping event, with buying-guide articles. The Coupondroid brand is owned by OhMyLabs S.L. and runs sister sites for other countries (coupondroid.com, .de, .fr, .it, .mx, .cl). The site exposes read-only machine interfaces for agents: an OpenAPI description at /openapi.json, an llms.txt site guide and a public, unauthenticated MCP server at /mcp/public.'
image: https://static.coupondroid.es/logo/coupondroid_logo_400.webp
layout: provider
mcp_servers:
- description: Remote MCP server at coupondroid.es; 6 tools listed.
  name: Coupondroid España MCP server
  slug: coupondroid-espa-a-mcp-server
modified: '2026-11-04'
name: Coupondroid España
nav: Providers
network: true
overview: 'Coupondroid España publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Deals, Discounts, and E-Commerce.


  The Coupondroid España catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid España''s developer surface includes authentication, support, and 28 more developer resources.'
plans:
- name: Coupondroid España Plans Pricing
  plan_count: 0
  slug: coupondroid-es-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Coupondroid España Rate Limits
  slug: coupondroid-es-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid España API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-es-rules
scopes:
- name: Coupondroid España Scopes
  scope_count: 3
  slug: coupondroid-es-scopes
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
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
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
  name: Coupondroid España Authentication
  slug: coupondroid-es-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Coupondroid España Domain Security
  slug: coupondroid-es-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-es-find-coupons
  url: https://artifacts.apis.io/coupondroid-es/skills/coupondroid-es-find-coupons.md
slug: coupondroid-es
tags:
- Company
- Coupons
- Deals
- Discounts
- E-Commerce
- Shopping
- Spain
- MCP
website: https://coupondroid.es/
---
