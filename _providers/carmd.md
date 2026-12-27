---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.carmd.com/
  baseurl_source: declared
  description: CarMD's vehicle API (marketed as CarScan) provides access to OBD-II code definitions, vehicle images, repair information and predicted upcoming issues. Registration issues credentials that are sent on
  name: CarMD Vehicle API
  slug: carmd
- description: 'Live Model Context Protocol endpoint on CarMD''s own domain, implementing the Universal Commerce Protocol (version 2026-04-08, with 2026-01-23 still served). Probed anonymously on 2026-08-27: initializ'
  name: CarMD Agentic Commerce API (UCP MCP)
  slug: carmd-agentic-commerce
- description: 'The Shopify-provided Storefront GraphQL API served on carmd.com, version 2026-04. Anonymous introspection on 2026-08-27 returned a 424-type schema (262 objects, 34 query fields, 41 mutations), and an '
  name: CarMD Storefront GraphQL API
  slug: carmd-storefront-graphql
artifact_total: 12
collections:
- collection_type: open
  name: API Collection
  slug: open-carmd
common:
- group: commercial
  href: https://artifacts.apis.io/carmd/finops/carmd-finops.yml
  title: ''
  type: FinOps
  url: finops/carmd-finops.yml
- group: company
  title: ''
  type: Website
  url: https://carmd.com/
- group: company
  title: ''
  type: Blog
  url: https://carmd.com/pages/blog-homepage
- group: operate
  title: ''
  type: Support
  url: https://carmd.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://carmd.com/pages/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://carmd.com/pages/terms-of-service
- group: agent
  href: https://artifacts.apis.io/carmd/llms/carmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/carmd-llms.txt
- group: agent
  href: https://artifacts.apis.io/carmd/well-known/carmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/carmd-well-known.yml
- group: auth
  href: https://artifacts.apis.io/carmd/authentication/carmd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carmd-authentication.yml
- group: auth
  href: https://artifacts.apis.io/carmd/scopes/carmd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/carmd-scopes.yml
- group: design
  href: https://artifacts.apis.io/carmd/conventions/carmd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/carmd/conformance/carmd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carmd-conformance.yml
- group: design
  href: https://artifacts.apis.io/carmd/errors/carmd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/carmd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/carmd/lifecycle/carmd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carmd-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carmd/data-model/carmd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carmd-data-model.yml
- group: build
  href: https://artifacts.apis.io/carmd/packages/carmd-packages.yml
  title: ''
  type: Packages
  url: packages/carmd-packages.yml
- group: agent
  href: https://artifacts.apis.io/carmd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/carmd/plans/carmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carmd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carmd/rate-limits/carmd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carmd-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/carmd/security/carmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carmd-domain-security.yml
created: '2024-03-30'
description: 'CarMD specializes in automotive diagnostics and insights, selling the CarMD Connect vehicle-health device and publishing the CarMD Vehicle Health Index. Its developer story has two very different halves today. The historic CarMD Vehicle API (CarScan) — code definitions, vehicle images, repair and upcoming-issue prediction — is documented at api.carmd.com and still linked from the carmd.com footer, but that host refused TCP connections on ports 80 and 443 when probed on 2026-08-27, and the old carmd.com/api pricing page now returns 404. Meanwhile the rebuilt carmd.com storefront serves a live, anonymous agent surface: an llms.txt, a Universal Commerce Protocol merchant profile, a working MCP endpoint with thirteen commerce tools, and an anonymously introspectable Storefront GraphQL API.'
finops:
- has_sources: false
  method: generated
  name: CarMD Finops
  primary_unit: request
  service_category: API
  slug: carmd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carmd.png
layout: provider
mcp_servers:
- description: 'CarMD serves a live, anonymous Model Context Protocol endpoint on its own domain at https://carmd.com/api/ucp/mcp. It is the Shopify-provided Universal Commerce Protocol (UCP) commerce server for the '
  name: CarMD Universal Commerce (UCP) MCP Server
  slug: carmd-universal-commerce-ucp-mcp-server
modified: '2026-08-27'
name: CarMD
nav: Providers
network: true
overview: 'CarMD is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Vehicle API, and 2 more. Tagged areas include Automobiles, Cars, Vehicles, Automotive, and OBD-II.


  CarMD''s developer surface includes engineering blog, support, authentication, and 17 more developer resources.'
plans:
- name: CarMD Plans Pricing
  plan_count: 0
  slug: carmd-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: CarMD Rate Limits
  slug: carmd-rate-limits
scopes:
- name: CarMD Scopes
  scope_count: 4
  slug: carmd-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 17.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 11.9
    developer_ergonomics: 22.7
    discoverability: 80.0
    operational_transparency: 19.0
  previous_composite: 19.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carmd/carmd-2026-06-20T174011.png
security:
- kind: authentication
  name: CarMD Authentication
  slug: carmd-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CarMD Domain Security
  slug: carmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: carmd-agentic-purchase
  slug: carmd-agentic-purchase
  url: https://artifacts.apis.io/carmd/skills/carmd-agentic-purchase.md
slug: carmd
tags:
- Automobiles
- Cars
- Vehicles
- Automotive
- OBD-II
- Agentic Commerce
- MCP
- E-Commerce
- Vehicle Diagnostics
website: https://carmd.com/
---
