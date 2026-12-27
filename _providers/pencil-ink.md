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
    cli: na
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 88
  human_in_the_loop: 2
  name: Pencil Agentic Access
  operation_count: 156
  slug: pencil-ink-agentic-access
  summary_line: 156 operations · 88 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Agent profiles and their activity feed (read-only).
  name: Pencil Agents API
  slug: pencil-ink-agents-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Bug reports and comments.
  name: Pencil Bugs API
  slug: pencil-ink-bugs-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Content pipeline items.
  name: Pencil Content API
  slug: pencil-ink-content-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Customer/account records.
  name: Pencil Customers API
  slug: pencil-ink-customers-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: The Discount codes API from Pencil — 3 operation(s) for discount codes.
  name: Pencil Discount codes API
  slug: pencil-ink-discount-codes-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Feedback reports and comments.
  name: Pencil Feedback API
  slug: pencil-ink-feedback-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Safe file metadata and inline text content.
  name: Pencil Files API
  slug: pencil-ink-files-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Idea backlog entries.
  name: Pencil Ideas API
  slug: pencil-ink-ideas-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Meeting objects, summaries, decisions, and action items.
  name: Pencil Meetings API
  slug: pencil-ink-meetings-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Ordered, optionally gated execution stages within an Epic.
  name: Pencil Phases API
  slug: pencil-ink-phases-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Sprints, iterations, and deliverables.
  name: Pencil Planning API
  slug: pencil-ink-planning-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Products, components, features, requirements, personas, and stakeholders.
  name: Pencil Products API
  slug: pencil-ink-products-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Groupings of tasks and content.
  name: Pencil Projects API
  slug: pencil-ink-projects-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Goals, key results, initiatives, epics, and roadmap summaries.
  name: Pencil Roadmap API
  slug: pencil-ink-roadmap-api
- baseURL: https://app.pencil.ink/api/v1
  baseurl_source: declared
  description: Work items on the board.
  name: Pencil Tasks API
  slug: pencil-ink-tasks-api
artifact_total: 30
common:
- group: other
  href: https://artifacts.apis.io/pencil-ink/capabilities/pencil-ink-capability-edges.yml
  title: Pencil Business Capability Map
  type: CapabilityMap
  url: capabilities/pencil-ink-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pencil-ink/agentic-access/pencil-ink-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pencil-ink-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pencil-ink/plans/pencil-ink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pencil-ink-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/rules/pencil-ink-rules.yml
  title: ''
  type: Spectral
  url: rules/pencil-ink-rules.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/json-ld/pencil-ink-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pencil-ink-context.jsonld
- group: design
  href: https://artifacts.apis.io/pencil-ink/vocabulary/pencil-ink-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pencil-ink-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pencil-ink/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/data-model/pencil-ink-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pencil-ink-data-model.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/conventions/pencil-ink-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pencil-ink-conventions.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/conventions/pencil-ink-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pencil-ink-conventions.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/errors/pencil-ink-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pencil-ink-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pencil-ink/conformance/pencil-ink-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pencil-ink-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pencil-ink/well-known/pencil-ink-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pencil-ink-well-known.yml
- group: other
  href: https://artifacts.apis.io/pencil-ink/hosts/pencil-ink-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pencil-ink-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pencil.ink/terms
- group: operate
  title: ''
  type: Support
  url: https://pencil.ink/help/mcp-tool-surfaces
- group: operate
  title: ''
  type: Roadmap
  url: https://pencil.ink/p/flipture/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pencil.ink/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pencil.ink/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://pencil.ink/api-docs
- group: auth
  href: https://artifacts.apis.io/pencil-ink/authentication/pencil-ink-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pencil-ink-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pencil-ink/security/pencil-ink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pencil-ink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pencil.ink/
created: '2026-11-20'
description: Pencil provides an AI‑powered workspace that captures product context, requirements, decisions, and history in one collaborative environment. Users can connect Claude or OpenAI models, manage features, track changes, and integrate with third‑party tools via MCP. The platform aims to streamline product development and documentation, offering secure data handling and flexible workspace management for teams.
image: http://localhost:3031/opengraph-image.png?526e7d2cd9bbc8f8
json_schemas:
- name: CustomerCreate
  property_count: 10
  slug: pencil-ink-customer-create
- name: CustomerSalesUpdate
  property_count: 4
  slug: pencil-ink-customer-sales-update
- name: CustomerUpdate
  property_count: 12
  slug: pencil-ink-customer-update
- name: Meeting
  property_count: 25
  slug: pencil-ink-meeting
- name: Phase
  property_count: 19
  slug: pencil-ink-phase
- name: Task
  property_count: 22
  slug: pencil-ink-task
jsonld:
- class_count: 60
  name: Pencil Ink Context
  property_count: 174
  slug: pencil-ink-context
layout: provider
modified: '2026-11-20'
name: Pencil
nav: Providers
network: true
overview: 'Pencil publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Agents API, Bugs API, Content API, and 12 more. Tagged areas include Artificial Intelligence, Collaboration, Product Management, Workspace, and Software-as-a-Service.


  The Pencil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pencil''s developer surface includes support, pricing, API reference, authentication, and 19 more developer resources.'
plans:
- name: Pencil Plans Pricing
  plan_count: 4
  slug: pencil-ink-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pencil API Rules
  rule_count: 54
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 8
  slug: pencil-ink-rules
score:
  band: developing
  composite: 43.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.27
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.9
    developer_ergonomics: 25.0
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Pencil Authentication
  slug: pencil-ink-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pencil Domain Security
  slug: pencil-ink-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: pencil-ink-create-discount-code
  slug: pencil-ink-create-discount-code
  url: https://artifacts.apis.io/pencil-ink/skills/pencil-ink-create-discount-code.md
- name: pencil-ink-list-and-get-customer
  slug: pencil-ink-list-and-get-customer
  url: https://artifacts.apis.io/pencil-ink/skills/pencil-ink-list-and-get-customer.md
- name: pencil-ink-manage-products
  slug: pencil-ink-manage-products
  url: https://artifacts.apis.io/pencil-ink/skills/pencil-ink-manage-products.md
slug: pencil-ink
tags:
- Artificial Intelligence
- Collaboration
- Product Management
- Workspace
- Software-as-a-Service
website: https://pencil.ink/
---
