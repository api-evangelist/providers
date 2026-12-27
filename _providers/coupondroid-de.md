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
  name: Coupondroid Deutschland Agentic Access
  operation_count: 9
  slug: coupondroid-de-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.de
  baseurl_source: declared
  description: The A2a API from Coupondroid Deutschland — 1 operation(s) for a2a.
  name: Coupondroid Deutschland A2a API
  slug: coupondroid-de-a2a-api
- baseURL: https://coupondroid.de
  baseurl_source: declared
  description: The Auth.md API from Coupondroid Deutschland — 1 operation(s) for auth.md.
  name: Coupondroid Deutschland Auth.md API
  slug: coupondroid-de-auth-md-api
- baseURL: https://coupondroid.de
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid Deutschland — 1 operation(s) for llms.txt.
  name: Coupondroid Deutschland Llms.txt API
  slug: coupondroid-de-llms-txt-api
- baseURL: https://coupondroid.de
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid Deutschland — 3 operation(s) for mcp.
  name: Coupondroid Deutschland MCP API
  slug: coupondroid-de-mcp-api
- baseURL: https://coupondroid.de
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid Deutschland — 3 operation(s) for .well known.
  name: Coupondroid Deutschland .well Known API
  slug: coupondroid-de-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-de/capabilities/coupondroid-de-capability-edges.yml
  title: Coupondroid Deutschland Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-de-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/vocabulary/coupondroid-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-de-vocabulary.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://coupondroid.de/mcp/public
- group: agent
  href: https://artifacts.apis.io/coupondroid-de/agentic-access/coupondroid-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-de-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-de/rate-limits/coupondroid-de-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-de-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/rules/coupondroid-de-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-de-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/conventions/coupondroid-de-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-de-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/lifecycle/coupondroid-de-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coupondroid-de-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/errors/coupondroid-de-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-de-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/errors/coupondroid-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-de/conformance/coupondroid-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-de-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-de/overlays/coupondroid-de-agent-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-de-agent-apis-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coupondroid-de/llms/coupondroid-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coupondroid-de-llms.txt
- group: other
  href: https://artifacts.apis.io/coupondroid-de/a2a/coupondroid-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/coupondroid-de-a2a.yml
- group: build
  href: https://artifacts.apis.io/coupondroid-de/mcp/coupondroid-de-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-de/well-known/coupondroid-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-de/hosts/coupondroid-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-de/vendors/coupondroid-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-de-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-de/scopes/coupondroid-de-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-de-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-de/authentication/coupondroid-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-de-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-de/security/coupondroid-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.de/
- group: company
  title: ''
  type: About
  url: https://coupondroid.de/corp/ueber-uns
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.de/kontakt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.de/corp/nutzungsbedingungen
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.de/corp/datenschutz
- group: other
  title: ''
  type: CookiePolicy
  url: https://coupondroid.de/corp/cookie-richtlinie
- group: commercial
  href: https://artifacts.apis.io/coupondroid-de/terms/coupondroid-de-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-de-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-de/privacy/coupondroid-de-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-de-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-de/eligibility/coupondroid-de-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-de-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-de/ai-preferences/coupondroid-de-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-de-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-de/data-license/coupondroid-de-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-de-data-license.yml
created: '2026-11-04'
description: 'Coupondroid Deutschland (coupondroid.de) is a German-language coupon and deals site publishing verified voucher codes (Gutscheincodes), discounts and offers for online shops in Germany such as Amazon, Zalando, Otto, MediaMarkt and Lidl, organised by shop and category. It is operated by OhMyLabs S.L., a Spanish company that runs the Coupondroid brand in several countries including Spain, Mexico, Chile, France, Italy and the USA. Surfaced via the API Evangelist harvest backlog (source: mcp-registry).'
image: https://static.coupondroid.de/logo/coupondroid_logo_400.webp
layout: provider
mcp_servers:
- description: ''
  name: Coupondroid Deutschland MCP Server
  slug: public
modified: '2026-11-04'
name: Coupondroid Deutschland
nav: Providers
network: true
overview: 'Coupondroid Deutschland publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Deals, Discounts, and E-Commerce.


  The Coupondroid Deutschland catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid Deutschland''s developer surface includes authentication, support, and 31 more developer resources.'
plans:
- name: Coupondroid Deutschland Plans Pricing
  plan_count: 0
  slug: coupondroid-de-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 1
  name: Coupondroid Deutschland Rate Limits
  slug: coupondroid-de-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid Deutschland API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-de-rules
scopes:
- name: Coupondroid Deutschland Scopes
  scope_count: 3
  slug: coupondroid-de-scopes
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
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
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
  name: Coupondroid Deutschland Authentication
  slug: coupondroid-de-authentication
  summary_line: none/oauth2/http-bearer · 3 schemes
- kind: domain-security
  name: Coupondroid Deutschland Domain Security
  slug: coupondroid-de-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-de-find-coupons
  url: https://artifacts.apis.io/coupondroid-de/skills/coupondroid-de-find-coupons.md
slug: coupondroid-de
tags:
- Company
- Coupons
- Deals
- Discounts
- E-Commerce
- Germany
- Shopping
- Vouchers
website: https://coupondroid.de/
---
