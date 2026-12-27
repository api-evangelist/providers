---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    error_semantics: derived
    event_surface_described: documented
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only API for searching jobs and retrieving company and job details.
  name: Freehire Public API
  slug: freehire-public-api
- baseURL: https://freehire.me/api/v1
  baseurl_source: declared
  description: 'Public, read-only freehire API: search IT jobs, read the live filter'
  name: freehire public API API
  slug: freehire-public-api-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/freehire-me/rules/freehire-me-rules.yml
  title: ''
  type: Spectral
  url: rules/freehire-me-rules.yml
- group: design
  href: https://artifacts.apis.io/freehire-me/json-ld/freehire-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freehire-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/freehire-me/vocabulary/freehire-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freehire-me-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/freehire-me/plans/freehire-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freehire-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/freehire-me/data-model/freehire-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freehire-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/freehire-me/cli/freehire-me-cli.yml
  title: ''
  type: CLI
  url: cli/freehire-me-cli.yml
- group: design
  href: https://artifacts.apis.io/freehire-me/errors/freehire-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freehire-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freehire-me/conformance/freehire-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freehire-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freehire-me/llms/freehire-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freehire-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/freehire-me/mcp/freehire-me-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freehire-me-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freehire-me/well-known/freehire-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freehire-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/freehire-me/hosts/freehire-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freehire-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/freehire-me/vendors/freehire-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freehire-me-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://freehire.me/skills/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freehire.me/terms
- group: operate
  title: ''
  type: Support
  url: https://freehire.me/support
- group: operate
  title: ''
  type: StatusPage
  url: https://freehire.me/status
- group: auth
  title: ''
  type: Security
  url: https://freehire.me/collections/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freehire.me/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://freehire.me/collections/media
- group: company
  title: ''
  type: Blog
  url: https://freehire.me/blog
- group: docs
  title: ''
  type: APIReference
  url: https://freehire.me/docs/api
- group: auth
  href: https://artifacts.apis.io/freehire-me/security/freehire-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freehire-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freehire.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://freehire.me/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strelov1/freehire
created: '2026-11-08'
description: Freehire is an open-source search engine for tech jobs. It indexes millions of openings directly from company career boards, deduplicates them, and tags each listing with technology stack, seniority level, and location. The service is free and open source, offering a Jobs API and a command‑line client for developers to integrate job search into their applications.
image: https://freehire.me/apple-touch-icon.png
json_schemas:
- name: CompanyDetail
  property_count: 27
  slug: freehire-me-company-detail
- name: CompanyRef
  property_count: 3
  slug: freehire-me-company-ref
- name: CompanySummary
  property_count: 9
  slug: freehire-me-company-summary
- name: FacetsEnvelope
  property_count: 2
  slug: freehire-me-facets-envelope
- name: Job
  property_count: 43
  slug: freehire-me-job
- name: PaginationMeta
  property_count: 5
  slug: freehire-me-pagination-meta
jsonld:
- class_count: 15
  name: Freehire Me Context
  property_count: 106
  slug: freehire-me-context
layout: provider
mcp_servers:
- description: Remote MCP server at freehire.me.
  name: Freehire MCP Server
  slug: freehire-me-mcp-yml
modified: '2026-11-08'
name: Freehire
nav: Providers
network: true
overview: 'Freehire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including public API API, and 1 more. Tagged areas include Job Search, Open Source, Tech Jobs, and CLI.


  The Freehire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freehire''s developer surface includes CLI, support, engineering blog, API reference, pricing, and 21 more developer resources.'
plans:
- name: Freehire Plans Pricing
  plan_count: 4
  slug: freehire-me-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Freehire API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 5
  slug: freehire-me-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 42.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.73
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 45.6
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 35.7
  previous_composite: 43.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/freehire-me/freehire-me-2026-12-08T210752.png
security:
- kind: domain-security
  name: Freehire Domain Security
  slug: freehire-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freehire-me
tags:
- Job Search
- Open Source
- Tech Jobs
- CLI
website: https://freehire.me/
---
