---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Three Model Context Protocol endpoints registered under the mcp REST namespace on thepicklr.com, exposed by the Novamira WordPress plugin (v1.11.4). The canonical one, /wp-json/mcp/novamira-oauth, is '
  name: The Picklr MCP Server
  slug: the-picklr-mcp-server
- description: 'The public WordPress REST API (wp-json) of the The Picklr website at thepicklr.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs'
  name: The Picklr Website (WordPress REST)
  slug: thepicklr-com-website-wordpress-rest
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/the-picklr/overlays/the-picklr-wordpress-rest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/the-picklr-wordpress-rest-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/the-picklr/security/the-picklr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-picklr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thepicklr.com/
- group: company
  title: ''
  type: Blog
  url: https://thepicklr.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://thepicklr.com/membership-and-pricing/
- group: operate
  title: ''
  type: HelpCenter
  url: https://thepicklr.com/membership-faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thepicklr.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thepicklr.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/the-picklr/llms/the-picklr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-picklr-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-picklr/well-known/the-picklr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-picklr-well-known.yml
- group: agent
  href: https://artifacts.apis.io/the-picklr/mcp/the-picklr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-picklr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/the-picklr/authentication/the-picklr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-picklr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-picklr/scopes/the-picklr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-picklr-scopes.yml
- group: design
  href: https://artifacts.apis.io/the-picklr/conformance/the-picklr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-picklr-conformance.yml
- group: design
  href: https://artifacts.apis.io/the-picklr/errors/the-picklr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/the-picklr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/the-picklr/lifecycle/the-picklr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/the-picklr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/the-picklr/conventions/the-picklr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/the-picklr-conventions.yml
- group: design
  href: https://artifacts.apis.io/the-picklr/data-model/the-picklr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/the-picklr-data-model.yml
- group: build
  href: https://artifacts.apis.io/the-picklr/packages/the-picklr-packages.yml
  title: ''
  type: Packages
  url: packages/the-picklr-packages.yml
- group: commercial
  href: https://artifacts.apis.io/the-picklr/plans/the-picklr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/the-picklr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/the-picklr/rate-limits/the-picklr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/the-picklr-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/the-picklr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/the-picklr/terms/the-picklr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/the-picklr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/the-picklr/privacy/the-picklr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/the-picklr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/the-picklr/eligibility/the-picklr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/the-picklr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/the-picklr/ai-preferences/the-picklr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/the-picklr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/the-picklr/data-license/the-picklr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/the-picklr-data-license.yml
created: '2026-08-30'
description: 'The Picklr is the largest indoor pickleball club franchise in North America, founded in 2021 in Utah by Jorge Barragan and Austin Wood and franchising since March 2023. It operates membership-based indoor facilities offering unlimited court reservations, open play, adult and junior coaching academies, leagues, tournaments and corporate events, with a single membership valid at every club nationwide. The company publishes no developer programme and sells no API product. It does, however, serve a genuine machine-readable surface from its own domain: a public WordPress REST API exposing 157 club locations plus pages, posts, press and events; a published llms.txt; and three live Model Context Protocol endpoints advertised through RFC 8414 and RFC 9728 discovery documents and gated by an OAuth 2.1 authorization server with PKCE and dynamic client registration. Court booking, membership billing and reservations run on PlayByPoint, a third-party platform, and are outside any Picklr-owned
  contract.'
image: https://thepicklr.com/wp-content/uploads/2022/12/logo.svg
layout: provider
mcp_servers:
- description: thepicklr.com serves live, remotely reachable Model Context Protocol endpoints. They are exposed by the Novamira WordPress plugin (v1.11.4) through the WordPress MCP adapter, and the site advertises t
  name: The Picklr MCP Server
  slug: the-picklr-mcp-server
modified: '2026-08-30'
name: The Picklr
nav: Providers
network: true
overview: 'The Picklr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Company, Sports, Pickleball, Fitness, and Franchising.


  The Picklr''s developer surface includes engineering blog, pricing, authentication, and 24 more developer resources.'
plans:
- name: The Picklr Plans Pricing
  plan_count: 6
  slug: the-picklr-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: The Picklr Rate Limits
  slug: the-picklr-rate-limits
scopes:
- name: The Picklr Scopes
  scope_count: 1
  slug: the-picklr-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 12.1
      score: 20.4
      weight: 0.15
    base: 24.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.88
  coverage:
    artifact_dirs: 28
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 21.5
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 25.9
  provenance:
    conformance: first-party
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/the-picklr/the-picklr-2026-09-02T163406.png
security:
- kind: authentication
  name: The Picklr Authentication
  slug: the-picklr-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Picklr Domain Security
  slug: the-picklr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: the-picklr-find-clubs
  slug: the-picklr-find-clubs
  url: https://artifacts.apis.io/the-picklr/skills/the-picklr-find-clubs.md
- name: the-picklr-read-content
  slug: the-picklr-read-content
  url: https://artifacts.apis.io/the-picklr/skills/the-picklr-read-content.md
slug: the-picklr
tags:
- Company
- Sports
- Pickleball
- Fitness
- Franchising
- Recreation
- Health and Wellness
- Consumer
- Content Management
- MCP
website: https://thepicklr.com/
---
