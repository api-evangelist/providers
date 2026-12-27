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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The machine-readable surface served by restor3d's corporate website. It is a stock WordPress REST API (namespaces wp/v2, wp-abilities/v1, mcp, plus SEO/caching plugin namespaces) covering site content
  name: restor3d Website Content API (WordPress REST + MCP)
  slug: restor3d-website-content-api-wordpress-rest-mcp
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.restor3d.com/
- group: operate
  title: ''
  type: Support
  url: https://www.restor3d.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://www.restor3d.com/news-press/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.restor3d.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/restor3d
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.restor3d.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.restor3d.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/restor3d/well-known/restor3d-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/restor3d-well-known.yml
- group: agent
  href: https://artifacts.apis.io/restor3d/mcp/restor3d-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/restor3d-mcp.yml
- group: auth
  href: https://artifacts.apis.io/restor3d/authentication/restor3d-authentication.yml
  title: ''
  type: Authentication
  url: authentication/restor3d-authentication.yml
- group: auth
  href: https://artifacts.apis.io/restor3d/scopes/restor3d-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/restor3d-scopes.yml
- group: design
  href: https://artifacts.apis.io/restor3d/conformance/restor3d-conformance.yml
  title: ''
  type: Conformance
  url: conformance/restor3d-conformance.yml
- group: auth
  href: https://artifacts.apis.io/restor3d/security/restor3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/restor3d-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/restor3d/plans/restor3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/restor3d-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/restor3d/rate-limits/restor3d-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/restor3d-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/restor3d/llms/restor3d-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/restor3d-llms.txt
- group: commercial
  href: https://artifacts.apis.io/restor3d/terms/restor3d-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/restor3d-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/restor3d/privacy/restor3d-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/restor3d-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/restor3d/eligibility/restor3d-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/restor3d-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/restor3d/ai-preferences/restor3d-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/restor3d-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/restor3d/data-license/restor3d-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/restor3d-data-license.yml
created: '2026-08-26'
description: restor3d is a Durham, North Carolina medical device manufacturer, founded in 2017 as a Duke University spinout, that designs and 3D-prints personalized musculoskeletal implants and the single-use instrumentation that goes with them. The company unites additive manufacturing of osseointegrative titanium and cobalt-chrome lattices, biomechanics research, and AI-driven planning and design-automation software to produce patient-matched total ankle, total knee, total hip and shoulder reconstruction systems, plus foot-and-ankle and spine fixation devices. Manufacturing and design are vertically integrated in-house, and the company sponsors device performance research at Duke. restor3d is a regulated device maker rather than a software vendor - it publishes no developer portal, no product or clinical API, no SDKs and no public OpenAPI. The only machine-readable surface it serves is its own corporate WordPress site, which exposes the standard WordPress REST API and an OAuth-protected
  Model Context Protocol endpoint over site content.
image: https://www.restor3d.com/wp-content/uploads/2024/12/Main-Brand-Logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.restor3d.com requiring OAuth.
  name: restor3d Website MCP Server
  slug: restor3d-website-mcp-server
modified: '2026-08-26'
name: restor3d
nav: Providers
network: true
overview: 'restor3d is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Medical Devices, Health, Orthopedics, 3D Printing, and Implants.


  restor3d''s developer surface includes support, engineering blog, authentication, and 18 more developer resources.'
plans:
- name: restor3d Plans Pricing
  plan_count: 0
  slug: restor3d-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: restor3d Rate Limits
  slug: restor3d-rate-limits
scopes:
- name: restor3d Scopes
  scope_count: 1
  slug: restor3d-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 12.1
      score: 22.1
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 21.2
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/restor3d/restor3d-2026-09-02T153605.png
security:
- kind: authentication
  name: restor3d Authentication
  slug: restor3d-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: restor3d Domain Security
  slug: restor3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: restor3d
tags:
- Medical Devices
- Health
- Orthopedics
- 3D Printing
- Implants
- Surgery
- Artificial Intelligence
- Manufacturing
- Company
website: https://www.restor3d.com/
---
