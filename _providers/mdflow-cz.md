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
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 0
  name: MDflow Agentic Access
  operation_count: 36
  slug: mdflow-cz-agentic-access
  summary_line: 36 operations · 23 acting
api_count: 1
apis:
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: The Documents API from MDflow — 8 operation(s) for documents.
  name: MDflow Documents API
  slug: mdflow-cz-documents-api
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: The Folders API from MDflow — 3 operation(s) for folders.
  name: MDflow Folders API
  slug: mdflow-cz-folders-api
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: Team API (/api/team/v1) — authenticated with a Team access token.
  name: MDflow Team documents API
  slug: mdflow-cz-team-documents-api
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: Team API (/api/team/v1) — authenticated with a Team access token.
  name: MDflow Team folders API
  slug: mdflow-cz-team-folders-api
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: Team API (/api/team/v1) — authenticated with a Team access token.
  name: MDflow Team workspaces API
  slug: mdflow-cz-team-workspaces-api
- baseURL: https://mdflow.cz
  baseurl_source: declared
  description: The Workspaces API from MDflow — 2 operation(s) for workspaces.
  name: MDflow Workspaces API
  slug: mdflow-cz-workspaces-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/mdflow-cz/agentic-access/mdflow-cz-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mdflow-cz-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mdflow-cz/plans/mdflow-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mdflow-cz-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mdflow-cz/rules/mdflow-cz-rules.yml
  title: ''
  type: Spectral
  url: rules/mdflow-cz-rules.yml
- group: design
  href: https://artifacts.apis.io/mdflow-cz/json-ld/mdflow-cz-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mdflow-cz-context.jsonld
- group: design
  href: https://artifacts.apis.io/mdflow-cz/vocabulary/mdflow-cz-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mdflow-cz-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mdflow-cz/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mdflow-cz/data-model/mdflow-cz-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mdflow-cz-data-model.yml
- group: auth
  href: https://artifacts.apis.io/mdflow-cz/authentication/mdflow-cz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mdflow-cz-authentication.yml
- group: design
  href: https://artifacts.apis.io/mdflow-cz/errors/mdflow-cz-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mdflow-cz-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mdflow-cz/conformance/mdflow-cz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mdflow-cz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mdflow-cz/llms/mdflow-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mdflow-cz-llms.txt
- group: other
  href: https://artifacts.apis.io/mdflow-cz/a2a/mdflow-cz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mdflow-cz-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mdflow-cz/well-known/mdflow-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mdflow-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/mdflow-cz/hosts/mdflow-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mdflow-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/mdflow-cz/vendors/mdflow-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mdflow-cz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mdflow.cz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mdflow.cz/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mdflow.cz/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://mdflow.cz/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://mdflow.cz/changelog
- group: company
  title: ''
  type: Blog
  url: https://mdflow.cz/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://mdflow.cz/blog/mdflow-mcp-setup-cursor-claude-desktop-codex
- group: docs
  title: ''
  type: APIReference
  url: https://mdflow.cz/docs/api
- group: auth
  href: https://artifacts.apis.io/mdflow-cz/security/mdflow-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mdflow-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mdflow.cz/
created: '2026-11-18'
description: MDflow provides an online markdown workspace that lets individuals, teams, and AI agents create, edit, share, and search plain markdown files. It includes features such as a Monaco‑based editor, task lists generated from checkboxes, public knowledgebase links, API and MCP interfaces for agents, and integrations with GitHub, Google Drive, OneDrive, and a web clipper. The service targets users who need portable documentation and context for both human collaboration and AI tooling.
image: https://mdflow.cz/opengraph-image?603316979c935018
json_schemas:
- name: DocumentListItem
  property_count: 9
  slug: mdflow-cz-document-list-item
- name: Document
  property_count: 11
  slug: mdflow-cz-document
- name: FolderDetail
  property_count: 10
  slug: mdflow-cz-folder-detail
- name: Folder
  property_count: 9
  slug: mdflow-cz-folder
- name: TeamFolder
  property_count: 7
  slug: mdflow-cz-team-folder
- name: TeamWorkspace
  property_count: 8
  slug: mdflow-cz-team-workspace
jsonld:
- class_count: 28
  name: Mdflow Cz Context
  property_count: 28
  slug: mdflow-cz-context
layout: provider
modified: '2026-11-18'
name: MDflow
nav: Providers
network: true
overview: 'MDflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Documents API, Folders API, Team documents API, and 3 more. Tagged areas include Markdown editor, Knowledge Base, AI Agents, and Web clipper.


  The MDflow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MDflow''s developer surface includes authentication, pricing, documentation, changelog, engineering blog, getting-started guide, API reference, and 18 more developer resources.'
plans:
- name: MDflow Plans Pricing
  plan_count: 3
  slug: mdflow-cz-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: MDflow API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: mdflow-cz-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.17
  coverage:
    artifact_dirs: 25
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 49.2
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
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mdflow-cz/mdflow-cz-2026-12-08T230508.png
security:
- kind: authentication
  name: MDflow Authentication
  slug: mdflow-cz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MDflow Domain Security
  slug: mdflow-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: mdflow-cz-create-and-list-folders
  slug: mdflow-cz-create-and-list-folders
  url: https://artifacts.apis.io/mdflow-cz/skills/mdflow-cz-create-and-list-folders.md
- name: mdflow-cz-create-and-list-team-folder-documents
  slug: mdflow-cz-create-and-list-team-folder-documents
  url: https://artifacts.apis.io/mdflow-cz/skills/mdflow-cz-create-and-list-team-folder-documents.md
- name: mdflow-cz-manage-documents
  slug: mdflow-cz-manage-documents
  url: https://artifacts.apis.io/mdflow-cz/skills/mdflow-cz-manage-documents.md
slug: mdflow-cz
tags:
- Markdown editor
- Knowledge Base
- AI Agents
- Web clipper
website: https://mdflow.cz/
---
