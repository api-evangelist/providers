---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Kamai Agentic Access
  operation_count: 32
  slug: kamai-io-agentic-access
  summary_line: 32 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: Upload a PDF. Use `upload/init`, then `PUT` the file, then `upload/complete` for anything large; `upload` sends the file in one request.
  name: Kamai Blueprints / Actions API
  slug: kamai-io-blueprints-actions-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: One sheet and everything Kamai found on it, with measurements in metres.
  name: Kamai Blueprints API
  slug: kamai-io-blueprints-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: 'What is printed on the sheet: every word with its position, and every table (schedules, legends, revision blocks).'
  name: Kamai Blueprints / Drawing text API
  slug: kamai-io-blueprints-drawing-text-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: 'Signed URLs for every file of a sheet: the original PDF, previews, the vector drawing and map tiles.'
  name: Kamai Blueprints / Files API
  slug: kamai-io-blueprints-files-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: 'Annotations on a sheet: revision clouds, highlights and notes with an arrow.'
  name: Kamai Blueprints / Markups API
  slug: kamai-io-blueprints-markups-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: 'Talk to the Kamai assistant about a sheet or a whole project, with history: every message sees its conversation''s earlier messages and nothing else.'
  name: Kamai Conversations API
  slug: kamai-io-conversations-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: Send a message; get the answer as a stream of events or as one JSON reply.
  name: Kamai Messages API
  slug: kamai-io-messages-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: Projects group sheets. Every key sees only its own user's projects.
  name: Kamai Projects API
  slug: kamai-io-projects-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: A job is one upload being read. Poll it until it is final.
  name: Kamai Projects / Jobs API
  slug: kamai-io-projects-jobs-api
- baseURL: https://api.kamai.io
  baseurl_source: declared
  description: One message and its answer. Rate an answer.
  name: Kamai Turns API
  slug: kamai-io-turns-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/kamai-io/capabilities/kamai-io-capability-edges.yml
  title: Kamai Business Capability Map
  type: CapabilityMap
  url: capabilities/kamai-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kamai-io/llms/kamai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kamai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/kamai-io/agentic-access/kamai-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kamai-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/rules/kamai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/kamai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/json-ld/kamai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/kamai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/kamai-io/vocabulary/kamai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kamai-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/kamai-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/data-model/kamai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/kamai-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/conventions/kamai-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/kamai-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/conventions/kamai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kamai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kamai-io/security/kamai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kamai-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kamai-io/authentication/kamai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kamai-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/errors/kamai-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kamai-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kamai-io/conformance/kamai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kamai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kamai-io/well-known/kamai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kamai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/kamai-io/hosts/kamai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kamai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/kamai-io/vendors/kamai-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kamai-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kamai.io/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://kamai.io/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kamai.io/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://kamai.io/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/KamaiEnterprises
- group: start
  title: ''
  type: DeveloperPortal
  url: https://kamai.io/developers/api
- group: company
  title: ''
  type: Website
  url: https://kamai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://kamai.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api.kamai.io/docs
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.kamai.io/openapi.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://kamai.io/.well-known/agent-skills/index.json
created: '2026-11-13'
description: Kamai Enterprises Ltd builds a foundational geometric model for the construction industry, using in‑house trained AI to read architectural blueprints and automatically extract structured data for estimating, planning and downstream workflows. The platform aims to streamline takeoff, reduce manual errors, and accelerate project delivery across architecture, engineering and construction firms.
image: https://kamai.io/og.jpg
json_schemas:
- name: BlueprintDetailsResponse
  property_count: 4
  slug: kamai-io-blueprint-details-response
- name: MarkupCreate
  property_count: 7
  slug: kamai-io-markup-create
- name: MarkupRecord
  property_count: 20
  slug: kamai-io-markup-record
- name: MarkupUpdate
  property_count: 6
  slug: kamai-io-markup-update
- name: PrintedTableResponse
  property_count: 7
  slug: kamai-io-printed-table-response
- name: SheetWordsResponse
  property_count: 11
  slug: kamai-io-sheet-words-response
jsonld:
- class_count: 83
  name: Kamai Io Context
  property_count: 219
  slug: kamai-io-context
layout: provider
modified: '2026-11-13'
name: Kamai
nav: Providers
network: true
overview: 'Kamai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Blueprints / Actions API, Blueprints API, Blueprints / Drawing text API, and 7 more. Tagged areas include Construction, Artificial Intelligence, Blueprint Extraction, Takeoff, and Estimation.


  The Kamai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Kamai''s developer surface includes authentication, support, documentation, API reference, and 24 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Kamai API Rules
  rule_count: 51
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 7
  slug: kamai-io-rules
score:
  band: developing
  composite: 42.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.26
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 43.6
    discoverability: 85.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kamai-io/kamai-io-2026-12-08T222354.png
security:
- kind: authentication
  name: Kamai Authentication
  slug: kamai-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kamai Domain Security
  slug: kamai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: kamai-io-conversation-management
  slug: kamai-io-conversation-management
  url: https://artifacts.apis.io/kamai-io/skills/kamai-io-conversation-management.md
- name: kamai-io-manage-markups
  slug: kamai-io-manage-markups
  url: https://artifacts.apis.io/kamai-io/skills/kamai-io-manage-markups.md
- name: kamai-io-manage-project-jobs
  slug: kamai-io-manage-project-jobs
  url: https://artifacts.apis.io/kamai-io/skills/kamai-io-manage-project-jobs.md
- name: kamai-io-manage-projects
  slug: kamai-io-manage-projects
  url: https://artifacts.apis.io/kamai-io/skills/kamai-io-manage-projects.md
- name: kamai-io-upload-blueprint
  slug: kamai-io-upload-blueprint
  url: https://artifacts.apis.io/kamai-io/skills/kamai-io-upload-blueprint.md
slug: kamai-io
tags:
- Construction
- Artificial Intelligence
- Blueprint Extraction
- Takeoff
- Estimation
- RFI extraction
- Submittal review
- Spec review
website: https://kamai.io/
---
