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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Orcha Agentic Access
  operation_count: 56
  slug: tryorcha-com-agentic-access
  summary_line: 56 operations · 33 acting
api_count: 1
apis:
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Manifest-based directory synchronization
  name: Orcha Directory sync API
  slug: tryorcha-com-directory-sync-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Agent feedback to workspace maintainers
  name: Orcha Feedback API
  slug: tryorcha-com-feedback-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Workspace file management
  name: Orcha Files API
  slug: tryorcha-com-files-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Read-only filesystem-shaped VFS access
  name: Orcha Filesystem API
  slug: tryorcha-com-filesystem-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Workspace folder management
  name: Orcha Folders API
  slug: tryorcha-com-folders-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: External document ingestion and indexing
  name: Orcha Ingestion API
  slug: tryorcha-com-ingestion-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Curated context sets agents load whole
  name: Orcha Memories API
  slug: tryorcha-com-memories-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Hybrid search and connected-source access
  name: Orcha Retrieval API
  slug: tryorcha-com-retrieval-api
- baseURL: https://app.tryorcha.com
  baseurl_source: declared
  description: Typed databases, records, fields, and views
  name: Orcha Structured databases API
  slug: tryorcha-com-structured-databases-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/tryorcha-com/capabilities/tryorcha-com-capability-edges.yml
  title: Orcha Business Capability Map
  type: CapabilityMap
  url: capabilities/tryorcha-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tryorcha-com/agentic-access/tryorcha-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryorcha-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tryorcha-com/plans/tryorcha-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryorcha-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/rules/tryorcha-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryorcha-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/json-ld/tryorcha-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryorcha-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryorcha-com/vocabulary/tryorcha-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryorcha-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryorcha-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/data-model/tryorcha-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryorcha-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/tryorcha-com/cli/tryorcha-com-cli.yml
  title: ''
  type: CLI
  url: cli/tryorcha-com-cli.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/conventions/tryorcha-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tryorcha-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/conventions/tryorcha-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryorcha-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tryorcha-com/authentication/tryorcha-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryorcha-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/errors/tryorcha-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryorcha-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryorcha-com/conformance/tryorcha-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryorcha-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryorcha-com/well-known/tryorcha-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryorcha-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryorcha-com/hosts/tryorcha-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryorcha-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryorcha-com/vendors/tryorcha-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryorcha-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tryorcha.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/tryorcha-com/security/tryorcha-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryorcha-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryorcha.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tryorcha.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.tryorcha.com/docs/reference/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryorcha.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryorcha.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryorcha.com/privacy
created: '2026-11-27'
description: Orcha provides a unified context layer that enables both humans and AI agents to share, retrieve, and collaborate on knowledge across tools and platforms. By offering a central repository of durable information, Orcha aims to reduce fragmentation of data and improve productivity for product teams, developers, and AI-driven workflows. The platform includes features such as team collaboration, pricing tiers, extensive documentation, and API access for integration with various services.
image: https://www.tryorcha.com/og-image.jpg
json_schemas:
- name: FileComment
  property_count: 9
  slug: tryorcha-com-file-comment
- name: File
  property_count: 10
  slug: tryorcha-com-file
- name: SearchRequest
  property_count: 9
  slug: tryorcha-com-search-request
- name: SearchResponse
  property_count: 3
  slug: tryorcha-com-search-response
- name: SyncRun
  property_count: 5
  slug: tryorcha-com-sync-run
- name: VfsExecResponse
  property_count: 6
  slug: tryorcha-com-vfs-exec-response
jsonld:
- class_count: 35
  name: Tryorcha Com Context
  property_count: 90
  slug: tryorcha-com-context
layout: provider
modified: '2026-11-27'
name: Orcha
nav: Providers
network: true
overview: 'Orcha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Directory sync API, Feedback API, Files API, and 6 more. Tagged areas include Artificial Intelligence, Knowledge, Collaboration, Platform, and Context.


  The Orcha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Orcha''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Orcha Plans Pricing
  plan_count: 6
  slug: tryorcha-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Orcha API Rules
  rule_count: 65
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 5
  slug: tryorcha-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Orcha Authentication
  slug: tryorcha-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Orcha Domain Security
  slug: tryorcha-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: tryorcha-com-create-database-with-record
  slug: tryorcha-com-create-database-with-record
  url: https://artifacts.apis.io/tryorcha-com/skills/tryorcha-com-create-database-with-record.md
- name: tryorcha-com-create-memory-with-members
  slug: tryorcha-com-create-memory-with-members
  url: https://artifacts.apis.io/tryorcha-com/skills/tryorcha-com-create-memory-with-members.md
- name: tryorcha-com-ingest-document
  slug: tryorcha-com-ingest-document
  url: https://artifacts.apis.io/tryorcha-com/skills/tryorcha-com-ingest-document.md
- name: tryorcha-com-retrieve-document
  slug: tryorcha-com-retrieve-document
  url: https://artifacts.apis.io/tryorcha-com/skills/tryorcha-com-retrieve-document.md
slug: tryorcha-com
tags:
- Artificial Intelligence
- Knowledge
- Collaboration
- Platform
- Context
website: https://tryorcha.com/
---
