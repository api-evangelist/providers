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
    agent_skills: partial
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
  score: 54.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coupondroid France Agentic Access
  operation_count: 9
  slug: coupondroid-fr-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 2
apis:
- baseURL: https://coupondroid.fr
  baseurl_source: declared
  description: The A2a API from Coupondroid France — 1 operation(s) for a2a.
  name: Coupondroid France A2a API
  slug: coupondroid-fr-a2a-api
- baseURL: https://coupondroid.fr
  baseurl_source: declared
  description: The Auth.md API from Coupondroid France — 1 operation(s) for auth.md.
  name: Coupondroid France Auth.md API
  slug: coupondroid-fr-auth-md-api
- baseURL: https://coupondroid.fr
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid France — 1 operation(s) for llms.txt.
  name: Coupondroid France Llms.txt API
  slug: coupondroid-fr-llms-txt-api
- baseURL: https://coupondroid.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid France — 3 operation(s) for mcp.
  name: Coupondroid France MCP API
  slug: coupondroid-fr-mcp-api
- baseURL: https://coupondroid.fr
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid France — 3 operation(s) for .well known.
  name: Coupondroid France .well Known API
  slug: coupondroid-fr-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/capabilities/coupondroid-fr-capability-edges.yml
  title: Coupondroid France Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-fr-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/vocabulary/coupondroid-fr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-fr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-fr/agentic-access/coupondroid-fr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-fr-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-fr/rate-limits/coupondroid-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-fr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/rules/coupondroid-fr-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-fr-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-fr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/conventions/coupondroid-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-fr-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/errors/coupondroid-fr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-fr-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/errors/coupondroid-fr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-fr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-fr/conformance/coupondroid-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-fr-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/overlays/coupondroid-fr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-fr-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-fr/llms/coupondroid-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-fr-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/a2a/coupondroid-fr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-fr-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-fr/mcp/coupondroid-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-fr/mcp/coupondroid-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coupondroid-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-fr/well-known/coupondroid-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/hosts/coupondroid-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/vendors/coupondroid-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-fr/authentication/coupondroid-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-fr/scopes/coupondroid-fr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-fr-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-fr/security/coupondroid-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.fr/
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.fr/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.fr/corp/conditions-generales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.fr/corp/politique-de-confidentialite
- group: company
  title: ''
  type: About
  url: https://coupondroid.fr/corp/qui-sommes-nous
- group: commercial
  href: https://artifacts.apis.io/coupondroid-fr/terms/coupondroid-fr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-fr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/privacy/coupondroid-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-fr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-fr/eligibility/coupondroid-fr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-fr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-fr/ai-preferences/coupondroid-fr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-fr-ai-preferences.yml
created: '2026-11-04'
description: Coupondroid France (coupondroid.fr) is a French-language coupon and deals site that aggregates, verifies and categorises promo codes, discount vouchers, flash sales and bons plans from online shops delivering in France (Amazon, Cdiscount, Fnac, Zalando, Sephora and others). It is published by OhMyLabs S.L., owner of the Coupondroid brand, which runs sister sites in Spain, Germany, Italy, Mexico, Chile and the US. The site earns affiliate commissions and exposes a public MCP endpoint (/mcp/public) for agents browsing its pages.
image: https://static.coupondroid.fr/logo/coupondroid_logo_400.webp
layout: provider
mcp_servers:
- description: Remote MCP server at coupondroid.fr; 6 tools listed.
  name: Coupondroid France public MCP server
  slug: coupondroid-france-public-mcp-server
modified: '2026-11-04'
name: Coupondroid France
nav: Providers
network: true
overview: 'Coupondroid France publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Promo Codes, Deals, and E-Commerce.


  The Coupondroid France catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid France''s developer surface includes authentication, support, and 28 more developer resources.'
plans:
- name: Coupondroid France Plans Pricing
  plan_count: 0
  slug: coupondroid-fr-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Coupondroid France Rate Limits
  slug: coupondroid-fr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid France API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-fr-rules
scopes:
- name: Coupondroid France Scopes
  scope_count: 3
  slug: coupondroid-fr-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 38.6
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
    base: 37.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 29
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 48.9
    developer_ergonomics: 27.3
    discoverability: 85.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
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
  name: Coupondroid France Authentication
  slug: coupondroid-fr-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Coupondroid France Domain Security
  slug: coupondroid-fr-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: find-coupons
slug: coupondroid-fr
tags:
- Company
- Coupons
- Promo Codes
- Deals
- E-Commerce
- Affiliate Marketing
- France
- MCP
website: https://coupondroid.fr/
---
