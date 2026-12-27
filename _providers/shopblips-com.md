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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.shopblips.com/v1/24-hour-list/account
  baseurl_source: declared
  description: 'REST API for reading Shopblips lead data with an OAuth bearer token for a Shopblips account: the free hourly and daily editions, purchased orders with their JSON rows and CSV files, and a lead search '
  name: Shopblips API
  slug: shopblips-api
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/shopblips-com/integrations/shopblips-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shopblips-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/shopblips-com/rate-limits/shopblips-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shopblips-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shopblips-com/plans/shopblips-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopblips-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/rules/shopblips-com-rules.yml
  title: ''
  type: Spectral
  url: rules/shopblips-com-rules.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/json-ld/shopblips-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shopblips-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/shopblips-com/vocabulary/shopblips-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shopblips-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shopblips-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/data-model/shopblips-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopblips-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/conventions/shopblips-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopblips-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shopblips-com/authentication/shopblips-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopblips-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopblips-com/scopes/shopblips-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shopblips-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/lifecycle/shopblips-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shopblips-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/errors/shopblips-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopblips-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopblips-com/conformance/shopblips-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopblips-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/shopblips-com/overlays/shopblips-com-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shopblips-com-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/shopblips-com/mcp/shopblips-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shopblips-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shopblips-com/well-known/shopblips-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopblips-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/shopblips-com/hosts/shopblips-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shopblips-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/shopblips-com/vendors/shopblips-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shopblips-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shopblips-com/security/shopblips-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopblips-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shopblips.com/
- group: docs
  title: ''
  type: Documentation
  url: https://shopblips.com/docs/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://shopblips.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://shopblips.com/faq/
- group: start
  title: ''
  type: Login
  url: https://shopblips.com/auth/start/?return_to=%2Fapp%2F
- group: start
  title: ''
  type: SignUp
  url: https://shopblips.com/auth/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shopblips.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shopblips.com/privacy/
- group: company
  title: ''
  type: About
  url: https://shopblips.com/about/
- group: company
  title: ''
  type: Blog
  url: https://shopblips.blogspot.com/
- group: other
  title: ''
  type: X
  url: https://x.com/shopblips
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@shopblips
- group: other
  title: ''
  type: Email
  url: mailto:hello@shopblips.com
created: '2026-12-24'
description: Shopblips publishes time-stamped lists of Shopify storefronts it has recently verified, aimed at agencies, Shopify app teams and independent researchers. Each row records when the store was first verified, its configured country and currency, detected apps and any published merchant contact. Lists are sold individually or by monthly subscription, with free hourly and daily editions, and account holders can read them through an OAuth-protected REST API and a hosted remote MCP server. Shopblips is operated by Craez LLC in Montana, United States.
image: https://shopblips.com/brand-assets/favicon.ico
json_schemas:
- name: PostV124HourListAccountLeadsSearchRequest
  property_count: 4
  slug: shopblips-com-post-v124-hour-list-account-leads-search-request
jsonld:
- class_count: 1
  name: Shopblips Com Context
  property_count: 4
  slug: shopblips-com-context
layout: provider
mcp_servers:
- description: ''
  name: Shopblips MCP Server
  slug: mcp
modified: '2026-12-24'
name: Shopblips
nav: Providers
network: true
overview: 'Shopblips is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Shopify, E-Commerce, Lead Generation, and Sales Intelligence.


  The Shopblips catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shopblips'' developer surface includes authentication, documentation, pricing, support, signup flow, engineering blog, YouTube channel, and 26 more developer resources.'
plans:
- name: Shopblips Plans Pricing
  plan_count: 4
  slug: shopblips-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Shopblips Rate Limits
  slug: shopblips-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Shopblips API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: shopblips-com-rules
scopes:
- name: Shopblips Scopes
  scope_count: 7
  slug: shopblips-com-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 77.2
    catalog_earned_first_party: 24.0
    catalog_gap: 37.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 21.0
    developer_ergonomics: 29.7
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Shopblips Authentication
  slug: shopblips-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shopblips Domain Security
  slug: shopblips-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: download-shopblips-order
  slug: shopblips-com-download-order
  url: https://artifacts.apis.io/shopblips-com/skills/shopblips-com-download-order.md
- name: read-shopblips-free-editions
  slug: shopblips-com-free-editions
  url: https://artifacts.apis.io/shopblips-com/skills/shopblips-com-free-editions.md
- name: search-shopblips-leads
  slug: shopblips-com-search-leads
  url: https://artifacts.apis.io/shopblips-com/skills/shopblips-com-search-leads.md
slug: shopblips-com
tags:
- Company
- Shopify
- E-Commerce
- Lead Generation
- Sales Intelligence
- MCP
- OAuth
website: https://shopblips.com/
---
