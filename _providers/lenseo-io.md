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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: LenSEO Agentic Access
  operation_count: 23
  slug: lenseo-io-agentic-access
  summary_line: 23 operations · 4 acting
api_count: 1
apis:
- description: A remote MCP (streamable HTTP) connector for AI assistants such as Claude and ChatGPT. Users sign in with their LenSEO account via OAuth (Clerk authorization server) or send an API key in the Authoriz
  name: LenSEO MCP Server
  slug: lenseo-mcp
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: The account a key works on.
  name: LenSEO Account API
  slug: lenseo-io-account-api
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: 'Businesses and their locations: find a location''s id here first.'
  name: LenSEO Locations API
  slug: lenseo-io-locations-api
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: The plan's actions and checks, and what AI answers say about you.
  name: LenSEO Plan API
  slug: lenseo-io-plan-api
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: PDF reports and view-only share links. Making a report is free.
  name: LenSEO Reports API
  slug: lenseo-io-reports-api
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: 'Rank scans: the four scores, the map''s squares and who shows up around you. Starting one spends credits.'
  name: LenSEO Scans API
  slug: lenseo-io-scans-api
- baseURL: https://lenseo.io
  baseurl_source: declared
  description: Have LenSEO send `scan.finished` or `report.ready` to your address.
  name: LenSEO Webhooks API
  slug: lenseo-io-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Lenseo Io Webhooks
  slug: lenseo-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/lenseo-io/mcp/lenseo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lenseo-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lenseo-io/agentic-access/lenseo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lenseo-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/lenseo-io/rate-limits/lenseo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lenseo-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lenseo-io/plans/lenseo-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lenseo-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/rules/lenseo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/lenseo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/json-ld/lenseo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lenseo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/lenseo-io/vocabulary/lenseo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lenseo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lenseo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/asyncapi/lenseo-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lenseo-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/data-model/lenseo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lenseo-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lenseo-io/changelog/lenseo-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lenseo-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/conventions/lenseo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lenseo-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/lifecycle/lenseo-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lenseo-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/errors/lenseo-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lenseo-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/errors/lenseo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lenseo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lenseo-io/conformance/lenseo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lenseo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lenseo-io/well-known/lenseo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lenseo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/lenseo-io/hosts/lenseo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lenseo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/lenseo-io/vendors/lenseo-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/lenseo-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lenseo-io/authentication/lenseo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lenseo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lenseo-io/security/lenseo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lenseo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lenseo.io/
- group: docs
  title: ''
  type: APIReference
  url: https://lenseo.io/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://lenseo.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://lenseo.io/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://lenseo.io/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://lenseo.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://lenseo.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://lenseo.io/help
- group: start
  title: ''
  type: SignUp
  url: https://lenseo.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://lenseo.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lenseo.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lenseo.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://lenseo.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://lenseo.io/privacy
created: '2026-12-25'
description: 'LenSEO is a Google Maps rank tracker for local businesses: it scans a grid of squares around a shop to show where it ranks for its keywords, who outranks it, how AI assistants such as ChatGPT, Gemini and Google''s AI answers mention it, and a plain-language to-do list of what to fix. It publishes a public REST API (bearer API keys, OpenAPI 3.1) for locations, rank scans, plans, AI visibility, PDF reports and webhooks, and a remote MCP connector for AI assistants at lenseo.io/mcp. LenSEO is run by LITECH SOLUTIONS LLC (Sheridan, Wyoming, USA).'
image: https://lenseo.io/share/lenseo-2026-11-26.jpg
json_schemas:
- name: PublicAIVisibility
  property_count: 7
  slug: lenseo-io-public-aivisibility
- name: PublicLocation
  property_count: 12
  slug: lenseo-io-public-location
- name: PublicMap
  property_count: 9
  slug: lenseo-io-public-map
- name: PublicReport
  property_count: 10
  slug: lenseo-io-public-report
- name: PublicScanPrice
  property_count: 6
  slug: lenseo-io-public-scan-price
- name: PublicScan
  property_count: 13
  slug: lenseo-io-public-scan
jsonld:
- class_count: 40
  name: Lenseo Io Context
  property_count: 96
  slug: lenseo-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at lenseo.io over streamable HTTP requiring OAuth.
  name: LenSEO MCP Server
  slug: io-lenseo-lenseo
modified: '2026-12-25'
name: LenSEO
nav: Providers
network: true
overview: 'LenSEO publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Locations API, Plan API, and 4 more. Tagged areas include Company, Local SEO, Google Maps, Rank Tracking, and SEO.


  The LenSEO catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  LenSEO''s developer surface includes changelog, authentication, API reference, documentation, getting-started guide, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: LenSEO Plans Pricing
  plan_count: 4
  slug: lenseo-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: LenSEO Rate Limits
  slug: lenseo-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: LenSEO API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: lenseo-io-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.85
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 48.3
    discoverability: 68.3
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: LenSEO Authentication
  slug: lenseo-io-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: LenSEO Domain Security
  slug: lenseo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: lenseo-check-local-rank
  slug: lenseo-check-local-rank
  url: https://artifacts.apis.io/lenseo-io/skills/lenseo-check-local-rank.md
- name: lenseo-run-scan-and-report
  slug: lenseo-run-scan-and-report
  url: https://artifacts.apis.io/lenseo-io/skills/lenseo-run-scan-and-report.md
slug: lenseo-io
tags:
- Company
- Local SEO
- Google Maps
- Rank Tracking
- SEO
- AI Visibility
- Marketing
- MCP
website: https://lenseo.io/
---
