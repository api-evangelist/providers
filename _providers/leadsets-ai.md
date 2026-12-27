---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Leadsets provides a B2B contact data API with endpoints for people and company search, enrichment, email verification, and website scraping.
  name: Leadsets API
  slug: leadsets-api
- baseURL: https://api.leadsets.ai
  baseurl_source: declared
  description: Leadsets API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Leadsets API
  slug: leadsets-ai-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/leadsets-ai/plans/leadsets-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leadsets-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/rules/leadsets-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/leadsets-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/json-ld/leadsets-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/leadsets-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/leadsets-ai/vocabulary/leadsets-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/leadsets-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/data-model/leadsets-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/leadsets-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/conventions/leadsets-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/leadsets-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/conventions/leadsets-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leadsets-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leadsets-ai/authentication/leadsets-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/leadsets-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/leadsets-ai/conformance/leadsets-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leadsets-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leadsets-ai/llms/leadsets-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leadsets-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/leadsets-ai/mcp/leadsets-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/leadsets-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/leadsets-ai/well-known/leadsets-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leadsets-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/leadsets-ai/hosts/leadsets-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leadsets-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/leadsets-ai/vendors/leadsets-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leadsets-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.leadsets.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://www.leadsets.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.leadsets.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.leadsets.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.leadsets.ai/login
- group: other
  title: ''
  type: Leadership
  url: https://www.leadsets.ai/pricing/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leadsets
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.leadsets.ai/docs/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.leadsets.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.leadsets.ai/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/leadsets-ai/security/leadsets-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leadsets-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.leadsets.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.leadsets.ai/docs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/leadsets/leadsets-skills
coverage:
  checked: '2026-12-07'
  detail: Provider offers documentation but no public OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.leadsets.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-07'
description: Leadsets provides a B2B contact data API and remote MCP server designed for AI agents. It offers searchable people and company records, enrichment of existing data, email verification, and website scraping. The service is priced from $29 per month with unlimited usage within fair‑use limits, and includes SDKs for TypeScript and Python. Based in Austin, Texas, Leadsets aims to streamline lead generation and sales intelligence for developers and enterprises.
image: https://www.leadsets.ai/og?path=%2F
json_schemas:
- name: GetJobsIdResponse
  property_count: 4
  slug: leadsets-ai-get-jobs-id-response
- name: GetV1JobsIdResponse
  property_count: 4
  slug: leadsets-ai-get-v1-jobs-id-response
- name: PostV1EmailsVerifyResponse
  property_count: 4
  slug: leadsets-ai-post-v1-emails-verify-response
- name: PostV1PeopleEnrichResponse
  property_count: 4
  slug: leadsets-ai-post-v1-people-enrich-response
- name: PostV1ScrapeCompanyResponse
  property_count: 12
  slug: leadsets-ai-post-v1-scrape-company-response
- name: PostV1ScrapeJobsResponse
  property_count: 13
  slug: leadsets-ai-post-v1-scrape-jobs-response
jsonld:
- class_count: 12
  name: Leadsets Ai Context
  property_count: 37
  slug: leadsets-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.leadsets.ai.
  name: Leadsets MCP Server
  slug: leadsets-ai-mcp-yml
modified: '2026-12-07'
name: Leadsets
nav: Providers
network: true
overview: 'Leadsets is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Contact Data, Lead Generation, Email Verification, and Artificial Intelligence.


  The Leadsets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Leadsets'' developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Leadsets Plans Pricing
  plan_count: 5
  slug: leadsets-ai-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Leadsets API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: leadsets-ai-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 43.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 45.8
    discoverability: 83.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leadsets-ai/leadsets-ai-2026-12-08T224138.png
security:
- kind: authentication
  name: Leadsets Authentication
  slug: leadsets-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Leadsets Domain Security
  slug: leadsets-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: leadsets-ai
tags:
- B2B
- Contact Data
- Lead Generation
- Email Verification
- Artificial Intelligence
website: https://www.leadsets.ai
---
