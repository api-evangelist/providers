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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: distinct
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
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: http://live-test.ravendb.net
  baseurl_source: declared
  description: 'RavenDB HTTP REST API served by each RavenDB server node: document commands (get, put, delete, batch) and query commands (query, patch-by-query, delete-by-query) under /databases/{database}/. Contract'
  name: RavenDB API
  slug: ravendb-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/ravendb/plans/ravendb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ravendb-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ravendb/rules/ravendb-rules.yml
  title: ''
  type: Spectral
  url: rules/ravendb-rules.yml
- group: design
  href: https://artifacts.apis.io/ravendb/json-ld/ravendb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ravendb-context.jsonld
- group: design
  href: https://artifacts.apis.io/ravendb/vocabulary/ravendb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ravendb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ravendb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ravendb/data-model/ravendb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ravendb-data-model.yml
- group: design
  href: https://artifacts.apis.io/ravendb/conventions/ravendb-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ravendb-conventions.yml
- group: design
  href: https://artifacts.apis.io/ravendb/lifecycle/ravendb-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ravendb-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ravendb/conformance/ravendb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ravendb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ravendb/llms/ravendb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ravendb-llms.txt
- group: other
  href: https://artifacts.apis.io/ravendb/hosts/ravendb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ravendb-hosts.yml
- group: other
  href: https://artifacts.apis.io/ravendb/vendors/ravendb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ravendb-vendors.yml
- group: build
  href: https://artifacts.apis.io/ravendb/packages/ravendb-packages.yml
  title: ''
  type: SDKs
  url: packages/ravendb-packages.yml
- group: build
  href: https://artifacts.apis.io/ravendb/packages/ravendb-packages.yml
  title: ''
  type: Packages
  url: packages/ravendb-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://ravendb.net/features/security/encryption
- group: auth
  href: https://artifacts.apis.io/ravendb/security/ravendb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ravendb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ravendb/security/ravendb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ravendb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ravendb.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ravendb.net/developer-hub
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ravendb.net
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ravendb.net/7.2/client-api/rest-api/rest-api-intro
- group: start
  title: ''
  type: GettingStarted
  url: https://ravendb.net/start
- group: operate
  title: ''
  type: Support
  url: https://ravendb.net/support
- group: company
  title: ''
  type: Blog
  url: https://ravendb.net/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ravendb
- group: operate
  title: ''
  type: Roadmap
  url: https://ravendb.net/about/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://ravendb.net/buy
- group: start
  title: ''
  type: SignUp
  url: https://ravendb.net/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ravendb.net/legal/website/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ravendb.net/legal/website/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://ravendb.net/why-ravendb/whats-new
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ravendb.net/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ravendb/skills
created: '2026-11-24'
description: RavenDB is a fully ACID NoSQL document database company (RavenDB Ltd., founded by Oren Eini) offering RavenDB On-Prem, the managed RavenDB Cloud, RavenDB Edge and Quill, a live context layer for AI. Developers work through first-party client SDKs (.NET, Java, Node.js, Python, PHP, Go) and an HTTP REST API served by every RavenDB server, with documented document, query, patch and bulk commands, data subscriptions, a Changes API and database-native AI agents.
image: https://ravendb.net/favicon.ico
json_schemas:
- name: GetDatabasesDemoDocsResponse
  property_count: 10
  slug: ravendb-get-databases-demo-docs-response
- name: PutDatabasesExampleDocsResponse
  property_count: 2
  slug: ravendb-put-databases-example-docs-response
jsonld:
- class_count: 3
  name: Ravendb Context
  property_count: 12
  slug: ravendb-context
layout: provider
modified: '2026-11-24'
name: RavenDB
nav: Providers
network: true
overview: 'RavenDB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Database, NoSQL, Document Database, and ACID.


  The RavenDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RavenDB''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: RavenDB Plans Pricing
  plan_count: 6
  slug: ravendb-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: RavenDB Rate Limits
  slug: ravendb-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: RavenDB API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: ravendb-rules
score:
  band: developing
  composite: 49.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 47.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.98
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: first-party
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
security:
- kind: domain-security
  name: RavenDB Domain Security
  slug: ravendb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: RavenDB Trust Center
  slug: ravendb-trust-center
  summary_line: trust center published
skill_count: 1
skills:
- name: ravendb
  slug: ravendb-official-SKILL
  url: https://artifacts.apis.io/ravendb/skills/ravendb-official-SKILL.md
slug: ravendb
tags:
- Company
- Database
- NoSQL
- Document Database
- ACID
- Database-as-a-Service
- AI Agents
- Vector Search
website: https://ravendb.net/
---
