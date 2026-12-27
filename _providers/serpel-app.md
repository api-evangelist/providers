---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 34.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Serpel API as documented publicly: 40 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Serpel API
  slug: serpel-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/serpel-app/capabilities/serpel-app-capability-edges.yml
  title: Serpel Business Capability Map
  type: CapabilityMap
  url: capabilities/serpel-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/serpel-app/rate-limits/serpel-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/serpel-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/serpel-app/plans/serpel-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/serpel-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/serpel-app/rules/serpel-app-rules.yml
  title: ''
  type: Spectral
  url: rules/serpel-app-rules.yml
- group: design
  href: https://artifacts.apis.io/serpel-app/json-ld/serpel-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/serpel-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/serpel-app/vocabulary/serpel-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/serpel-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/serpel-app/data-model/serpel-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/serpel-app-data-model.yml
- group: build
  href: https://artifacts.apis.io/serpel-app/cli/serpel-app-cli.yml
  title: ''
  type: CLI
  url: cli/serpel-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/serpel-app/changelog/serpel-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/serpel-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/serpel-app/conformance/serpel-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/serpel-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/serpel-app/llms/serpel-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/serpel-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/serpel-app/well-known/serpel-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/serpel-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/serpel-app/hosts/serpel-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/serpel-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/serpel-app/vendors/serpel-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/serpel-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://serpel.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://serpel.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://serpel.app/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://serpel.app/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://serpel.app/changelog
- group: company
  title: ''
  type: Blog
  url: https://serpel.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://serpel.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://serpel.app/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://serpel.app/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/serpel-app/security/serpel-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/serpel-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://serpel.app/
coverage:
  checked: '2026-11-24'
  detail: Provider's documentation pages are HTML without any published OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://serpel.app/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Serpel provides SEO tools for developers and coding agents, offering rank tracking across Google in multiple countries, site audits, AI visibility checks for ChatGPT and Google AI Overviews, and search data integration from Google Search Console and Bing. Available via a dashboard, CLI, REST API, and MCP server, it supports pay‑per‑credit pricing with a free starter credit, and stores data in Germany.
image: https://serpel.app/opengraph-image.png
json_schemas:
- name: GetProjectsIdRankingsSummaryResponse
  property_count: 5
  slug: serpel-app-get-projects-id-rankings-summary-response
- name: PostApiV1KeywordsResearchRequest
  property_count: 5
  slug: serpel-app-post-api-v1-keywords-research-request
- name: PostApiV1ProjectsProjectIdIssuesResponse
  property_count: 1
  slug: serpel-app-post-api-v1-projects-project-id-issues-response
- name: PostApiV1ProjectsRequest
  property_count: 4
  slug: serpel-app-post-api-v1-projects-request
- name: PostProjectsIdRankingsRequest
  property_count: 5
  slug: serpel-app-post-projects-id-rankings-request
- name: PostProjectsIdRankingsRunResponse
  property_count: 2
  slug: serpel-app-post-projects-id-rankings-run-response
jsonld:
- class_count: 18
  name: Serpel App Context
  property_count: 28
  slug: serpel-app-context
layout: provider
modified: '2026-11-24'
name: Serpel
nav: Providers
network: true
overview: 'Serpel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Developers, Artificial Intelligence, Rankings, and Monitoring.


  The Serpel catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Serpel''s developer surface includes CLI, changelog, documentation, engineering blog, pricing, signup flow, getting-started guide, and 18 more developer resources.'
plans:
- name: Serpel Plans Pricing
  plan_count: 3
  slug: serpel-app-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 1
  name: Serpel Rate Limits
  slug: serpel-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Serpel API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: serpel-app-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 40.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.63
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 41.9
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Serpel Domain Security
  slug: serpel-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: serpel-app
tags:
- SEO
- Developers
- Artificial Intelligence
- Rankings
- Monitoring
website: https://serpel.app/
---
