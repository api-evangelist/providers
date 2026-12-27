---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Takibi Base Agentic Access
  operation_count: 23
  slug: takibibase-com-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Ask API from Takibi Base, for ask.
  name: Takibi Base Ask API
  slug: takibibase-com-ask-api
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Documents API from Takibi Base, for documents.
  name: Takibi Base Documents API
  slug: takibibase-com-documents-api
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Notes API from Takibi Base, for notes.
  name: Takibi Base Notes API
  slug: takibibase-com-notes-api
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Projects API from Takibi Base, for projects.
  name: Takibi Base Projects API
  slug: takibibase-com-projects-api
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Search API from Takibi Base, for search.
  name: Takibi Base Search API
  slug: takibibase-com-search-api
- baseURL: https://app.takibibase.com
  baseurl_source: declared
  description: The Tasks API from Takibi Base, for tasks.
  name: Takibi Base Tasks API
  slug: takibibase-com-tasks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Takibibase Com Webhooks
  slug: takibibase-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/takibibase-com/agentic-access/takibibase-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/takibibase-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/takibibase-com/plans/takibibase-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/takibibase-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/rules/takibibase-com-rules.yml
  title: ''
  type: Spectral
  url: rules/takibibase-com-rules.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/json-ld/takibibase-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/takibibase-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/takibibase-com/vocabulary/takibibase-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/takibibase-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/takibibase-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/asyncapi/takibibase-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/takibibase-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/data-model/takibibase-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/takibibase-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/takibibase-com/cli/takibibase-com-cli.yml
  title: ''
  type: CLI
  url: cli/takibibase-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/takibibase-com/authentication/takibibase-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/takibibase-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/errors/takibibase-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/takibibase-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/takibibase-com/conformance/takibibase-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/takibibase-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/takibibase-com/well-known/takibibase-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/takibibase-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/takibibase-com/hosts/takibibase-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/takibibase-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/takibibase-com/vendors/takibibase-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/takibibase-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://takibibase.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://takibibase.com/docs/api
- group: auth
  href: https://artifacts.apis.io/takibibase-com/security/takibibase-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/takibibase-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://takibibase.com/
- group: docs
  title: ''
  type: Documentation
  url: https://takibibase.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://takibibase.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://takibibase.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://takibibase.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.takibibase.com
- group: company
  title: ''
  type: Blog
  url: https://takibibase.com/learn
created: '2026-11-26'
description: Takibi Base provides AI‑driven agents that automate client work for solo professionals. Users create a workspace where they upload documents, define briefs, and let ready‑made agents such as Content Writer, SEO Analyst, or Meeting Prep generate drafts, research, and audits. The platform includes task management, review workflows, and integrations with popular tools. It offers a 7‑day trial, subscription plans, and a privacy‑focused service operated by Deian Isac. The service emphasizes data ownership, with options to export work in Open Knowledge Format.
image: https://takibibase.com/og/home.jpg
json_schemas:
- name: ArtifactDetail
  property_count: 12
  slug: takibibase-com-artifact-detail
- name: Artifact
  property_count: 10
  slug: takibibase-com-artifact
- name: AskAnswer
  property_count: 8
  slug: takibibase-com-ask-answer
- name: SearchHit
  property_count: 8
  slug: takibibase-com-search-hit
- name: Task
  property_count: 37
  slug: takibibase-com-task
- name: TaskVersion
  property_count: 14
  slug: takibibase-com-task-version
jsonld:
- class_count: 12
  name: Takibibase Com Context
  property_count: 76
  slug: takibibase-com-context
layout: provider
modified: '2026-11-26'
name: Takibi Base
nav: Providers
network: true
overview: 'Takibi Base publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Ask API, Documents API, Notes API, and 3 more. Tagged areas include Artificial Intelligence, Automation, Software-as-a-Service, Solo Professionals, and Productivity.


  The Takibi Base catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Takibi Base''s developer surface includes CLI, authentication, changelog, API reference, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Takibi Base Plans Pricing
  plan_count: 2
  slug: takibibase-com-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Takibi Base API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: takibibase-com-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.31
  coverage:
    artifact_dirs: 23
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 71.4
    developer_ergonomics: 41.3
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Takibi Base Authentication
  slug: takibibase-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Takibi Base Domain Security
  slug: takibibase-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: takibibase-com-upload-and-read-document
  slug: takibibase-com-upload-and-read-document
  url: https://artifacts.apis.io/takibibase-com/skills/takibibase-com-upload-and-read-document.md
slug: takibibase-com
tags:
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Solo Professionals
- Productivity
website: https://takibibase.com/
---
