---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Reporters.io Agentic Access
  operation_count: 11
  slug: reporters-io-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://reporters.io/api/v1
  baseurl_source: declared
  description: The Account API from Reporters.io — 1 operation(s) for account.
  name: Reporters.io Account API
  slug: reporters-io-account-api
- baseURL: https://reporters.io/api/v1
  baseurl_source: declared
  description: The Metadata API from Reporters.io — 1 operation(s) for metadata.
  name: Reporters.io Metadata API
  slug: reporters-io-metadata-api
- baseURL: https://reporters.io/api/v1
  baseurl_source: declared
  description: The Outlets API from Reporters.io — 5 operation(s) for outlets.
  name: Reporters.io Outlets API
  slug: reporters-io-outlets-api
- baseURL: https://reporters.io/api/v1
  baseurl_source: declared
  description: The Reporters API from Reporters.io — 4 operation(s) for reporters.
  name: Reporters.io Reporters API
  slug: reporters-io-reporters-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/reporters-io/agentic-access/reporters-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/reporters-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/reporters-io/plans/reporters-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reporters-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/rules/reporters-io-rules.yml
  title: ''
  type: Spectral
  url: rules/reporters-io-rules.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/json-ld/reporters-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reporters-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/reporters-io/vocabulary/reporters-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reporters-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/reporters-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/data-model/reporters-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reporters-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/conventions/reporters-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/reporters-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/conventions/reporters-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/reporters-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/reporters-io/authentication/reporters-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/reporters-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/errors/reporters-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/reporters-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/reporters-io/conformance/reporters-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reporters-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/reporters-io/hosts/reporters-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/reporters-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/reporters-io/vendors/reporters-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/reporters-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://reporters.io/signup
- group: auth
  title: ''
  type: Security
  url: https://reporters.io/beats/security
- group: company
  title: ''
  type: Newsroom
  url: https://reporters.io/beats/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ricciflow-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reporters.io/developers/api
- group: auth
  href: https://artifacts.apis.io/reporters-io/security/reporters-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reporters-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reporters.io/
- group: docs
  title: ''
  type: Documentation
  url: https://reporters.io/api
- group: docs
  title: ''
  type: APIReference
  url: https://reporters.io/api
- group: start
  title: ''
  type: GettingStarted
  url: https://reporters.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://reporters.io/plans
- group: company
  title: ''
  type: Blog
  url: https://reporters.io/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reporters.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reporters.io/terms
created: '2026-11-24'
description: Reporters.io provides a journalist contact database API and MCP tools that enable developers to search for reporters, media outlets, and articles by topic, beat, and geography. The platform offers free and paid plans, exporting capabilities, and integrates with AI assistants. It includes comprehensive documentation, quickstart guides, and example code in Python and JavaScript, supporting both public search and paid contact detail retrieval.
image: https://reporters.io/thumbnail.png
json_schemas:
- name: Account
  property_count: 3
  slug: reporters-io-account
- name: ArticlePage
  property_count: 6
  slug: reporters-io-article-page
- name: Outlet
  property_count: 11
  slug: reporters-io-outlet
- name: ReporterPage
  property_count: 6
  slug: reporters-io-reporter-page
- name: Reporter
  property_count: 12
  slug: reporters-io-reporter
- name: SearchFilters
  property_count: 3
  slug: reporters-io-search-filters
jsonld:
- class_count: 13
  name: Reporters Io Context
  property_count: 52
  slug: reporters-io-context
layout: provider
modified: '2026-11-24'
name: Reporters.io
nav: Providers
network: true
overview: 'Reporters.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Metadata API, Outlets API, and 1 more. Tagged areas include Company, Journalism, Database, and MCP.


  The Reporters.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Reporters.io''s developer surface includes authentication, signup flow, documentation, API reference, getting-started guide, pricing, engineering blog, and 21 more developer resources.'
plans:
- name: Reporters.io Plans Pricing
  plan_count: 3
  slug: reporters-io-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Reporters.io API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: reporters-io-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.92
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.1
    developer_ergonomics: 52.9
    discoverability: 58.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Reporters.io Authentication
  slug: reporters-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Reporters.io Domain Security
  slug: reporters-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: reporters-io-outlet-retrieval
  slug: reporters-io-outlet-retrieval
  url: https://artifacts.apis.io/reporters-io/skills/reporters-io-outlet-retrieval.md
- name: reporters-io-reporter-workflow
  slug: reporters-io-reporter-workflow
  url: https://artifacts.apis.io/reporters-io/skills/reporters-io-reporter-workflow.md
slug: reporters-io
tags:
- Company
- Journalism
- Database
- MCP
website: https://reporters.io/
---
