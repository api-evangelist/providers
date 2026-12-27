---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - plans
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
  score: 55.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Coupondroid Agentic Access
  operation_count: 9
  slug: coupondroid-com-agentic-access
  summary_line: 9 operations · 3 acting
api_count: 1
apis:
- baseURL: https://coupondroid.com
  baseurl_source: declared
  description: The A2a API from Coupondroid — 1 operation(s) for a2a.
  name: Coupondroid A2a API
  slug: coupondroid-com-a2a-api
- baseURL: https://coupondroid.com
  baseurl_source: declared
  description: The Auth.md API from Coupondroid — 1 operation(s) for auth.md.
  name: Coupondroid Auth.md API
  slug: coupondroid-com-auth-md-api
- baseURL: https://coupondroid.com
  baseurl_source: declared
  description: The Llms.txt API from Coupondroid — 1 operation(s) for llms.txt.
  name: Coupondroid Llms.txt API
  slug: coupondroid-com-llms-txt-api
- baseURL: https://coupondroid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Mcp API from Coupondroid — 3 operation(s) for mcp.
  name: Coupondroid MCP API
  slug: coupondroid-com-mcp-api
- baseURL: https://coupondroid.com
  baseurl_source: declared
  conformant_ops: 0
  description: The .well Known API from Coupondroid — 3 operation(s) for .well known.
  name: Coupondroid .well Known API
  slug: coupondroid-com-well-known-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/coupondroid-com/capabilities/coupondroid-com-capability-edges.yml
  title: Coupondroid Business Capability Map
  type: CapabilityMap
  url: capabilities/coupondroid-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-com/vocabulary/coupondroid-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coupondroid-com-vocabulary.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://coupondroid.com/mcp/public
- group: agent
  href: https://artifacts.apis.io/coupondroid-com/agentic-access/coupondroid-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coupondroid-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coupondroid-com/rate-limits/coupondroid-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupondroid-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-com/plans/coupondroid-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coupondroid-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-com/rules/coupondroid-com-rules.yml
  title: ''
  type: Spectral
  url: rules/coupondroid-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-com/conventions/coupondroid-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupondroid-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-com/errors/coupondroid-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coupondroid-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coupondroid-com/conformance/coupondroid-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coupondroid-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-com/overlays/coupondroid-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coupondroid-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/coupondroid-com/mcp/coupondroid-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupondroid-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupondroid-com/well-known/coupondroid-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coupondroid-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-com/hosts/coupondroid-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupondroid-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-com/vendors/coupondroid-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupondroid-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-com/scopes/coupondroid-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupondroid-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-com/authentication/coupondroid-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupondroid-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupondroid-com/security/coupondroid-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupondroid-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coupondroid.com/
- group: company
  title: ''
  type: About
  url: https://coupondroid.com/corp/about-us
- group: operate
  title: ''
  type: Support
  url: https://coupondroid.com/contact
- group: auth
  title: ''
  type: Authentication
  url: https://coupondroid.com/auth.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coupondroid.com/corp/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coupondroid.com/corp/privacy-policy
- group: other
  title: ''
  type: CookiePolicy
  url: https://coupondroid.com/corp/cookie-policy
- group: auth
  title: ''
  type: AffiliateDisclosure
  url: https://coupondroid.com/corp/affiliate-disclosure
- group: commercial
  href: https://artifacts.apis.io/coupondroid-com/terms/coupondroid-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coupondroid-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-com/privacy/coupondroid-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupondroid-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coupondroid-com/eligibility/coupondroid-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coupondroid-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/coupondroid-com/ai-preferences/coupondroid-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/coupondroid-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/coupondroid-com/data-license/coupondroid-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coupondroid-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coupondroid.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: 'Coupondroid (coupondroid.com, also styled CouponDroid) is a free coupon and deals publisher for people shopping online in the United States. It tracks promotions and discount codes across US retailers such as Amazon, Walmart, Target and Best Buy, verifies which are live, and lists them on one page per store and category, earning revenue through affiliate links rather than selling goods. It runs sibling sites for other markets (coupondroid.de, .es, .fr, .it, .mx, .cl) and publishes machine interfaces for AI agents: a read-only public MCP server, an A2A agent with an agent card, an OpenAPI description at /openapi.json, and a team-only management MCP server.'
image: https://static.coupondroid.com/logo/coupondroid_logo_400.webp
layout: provider
mcp_servers:
- description: ''
  name: Coupondroid MCP Server
  slug: public
modified: '2026-11-04'
name: Coupondroid
nav: Providers
network: true
overview: 'Coupondroid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including A2a API, Auth.md API, Llms.txt API, and 2 more. Tagged areas include Company, Coupons, Deals, E-Commerce, and Shopping.


  The Coupondroid catalog on APIs.io includes 1 Spectral governance ruleset.


  Coupondroid''s developer surface includes authentication, support, and 31 more developer resources.'
plans:
- name: Coupondroid Plans Pricing
  plan_count: 1
  slug: coupondroid-com-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Coupondroid Rate Limits
  slug: coupondroid-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Coupondroid API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: coupondroid-com-rules
scopes:
- name: Coupondroid Scopes
  scope_count: 3
  slug: coupondroid-com-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 41.0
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
    base: 39.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.0
  coverage:
    artifact_dirs: 30
    catalog_earned: 58.8
    catalog_earned_first_party: 16.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 48.9
    developer_ergonomics: 23.3
    discoverability: 78.3
    operational_transparency: 19.0
  previous_composite: 41.0
  provenance:
    agentic_access: derived
    conformance: derived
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
  name: Coupondroid Authentication
  slug: coupondroid-com-authentication
  summary_line: none/oauth2 · 2 schemes
- kind: domain-security
  name: Coupondroid Domain Security
  slug: coupondroid-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: find-coupons
  slug: coupondroid-com-find-coupons
  url: https://artifacts.apis.io/coupondroid-com/skills/coupondroid-com-find-coupons.md
slug: coupondroid-com
tags:
- Company
- Coupons
- Deals
- E-Commerce
- Shopping
- Affiliate Marketing
- MCP
- AI Agents
website: https://coupondroid.com/
---
