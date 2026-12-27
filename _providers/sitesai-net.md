---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for SitesAI app, providing access to AI connector tools and other resources.
  name: SitesAI REST API
  slug: sitesai-rest-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/sitesai-net/mcp/sitesai-net-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/sitesai-net-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/sitesai-net/plans/sitesai-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitesai-net-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sitesai-net/authentication/sitesai-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sitesai-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sitesai-net/scopes/sitesai-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sitesai-net-scopes.yml
- group: agent
  href: https://artifacts.apis.io/sitesai-net/llms/sitesai-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitesai-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitesai-net/well-known/sitesai-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitesai-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitesai-net/hosts/sitesai-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitesai-net-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sitesai-net/security/sitesai-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitesai-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitesai.net/
- group: company
  title: ''
  type: Blog
  url: https://sitesai.net/blog
- group: docs
  title: ''
  type: Documentation
  url: https://sitesai.net/blog
- group: start
  title: ''
  type: Login
  url: https://app.sitesai.net/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://sitesai.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sitesai.net/privacy
- group: operate
  title: ''
  type: Support
  url: https://sitesai.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sitesai.net/terms
- group: commercial
  href: https://artifacts.apis.io/sitesai-net/terms/sitesai-net-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sitesai-net-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sitesai-net/privacy/sitesai-net-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sitesai-net-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sitesai-net/eligibility/sitesai-net-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sitesai-net-eligibility.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation describes a REST API at /api/ai/v1 but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec is published.
  evidence:
  - status: 200
    url: https://sitesai.net/blog/ai-connector-142-tools-and-an-api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-30'
description: SitesAI provides cloud-based estimating and field management software for civil and earthmoving teams in Australia. It enables users to generate cut‑and‑fill calculations from PDF plans, manage crews, equipment, safety compliance, digital dockets, and project quotes, all through a web app and AI‑powered connectors.
image: https://sitesai.net/assets/og-image.png
layout: provider
modified: '2026-10-30'
name: sitesai-net
nav: Providers
network: true
overview: 'sitesai-net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Earthworks, Estimating, and Field-Software.


  sitesai-net''s developer surface includes authentication, engineering blog, documentation, pricing, support, and 14 more developer resources.'
plans:
- name: sitesai-net Plans Pricing
  plan_count: 10
  slug: sitesai-net-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: sitesai-net Rate Limits
  slug: sitesai-net-rate-limits
scopes:
- name: sitesai-net Scopes
  scope_count: 3
  slug: sitesai-net-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 27.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 27
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sitesai-net/sitesai-net-2026-11-03T143247.png
security:
- kind: authentication
  name: sitesai-net Authentication
  slug: sitesai-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: sitesai-net Domain Security
  slug: sitesai-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sitesai-net
tags:
- Company
- Construction
- Earthworks
- Estimating
- Field-Software
website: https://sitesai.net/
---
