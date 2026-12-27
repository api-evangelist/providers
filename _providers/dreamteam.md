---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 53.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Dreamteam Agentic Access
  operation_count: 17
  slug: dreamteam-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 2
apis:
- description: Remote MCP server that lets AI assistants read and update Dreamteam CRM data. Dreamteam's MCP documentation gives one address for every workspace, https://mcp.dreamteamcrm.ai/mcp, connected via OAuth;
  name: Dreamteam CRM MCP Server
  slug: dreamteam-crm-mcp-server
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: Query records by criteria without pulling every record and filtering client-side. Use **Filter** for any combination of conditions on one or more fields. Use **Batch Fetch by IDs** when you already ha
  name: Dreamteam Find Records API
  slug: dreamteam-find-records-api
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: Look up deal pipelines and their stages. Use these endpoints when creating deals (you'll need the `pipeline_id` and initial `stage_id`), when displaying pipeline structure in your own UI, or when chec
  name: Dreamteam Pipelines API
  slug: dreamteam-pipelines-api
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: Create, get, and update records for any object type — contact, company, deal, note, meeting, task.
  name: Dreamteam Records API
  slug: dreamteam-records-api
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: 'Discover the field schema and available association types for any object. Call these before creating, updating, or filtering records — they tell you the valid field names, types, and constraints, and '
  name: Dreamteam Schema API
  slug: dreamteam-schema-api
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: Create, edit, complete, delete, and reassign tasks. Tasks are records, so create/edit/complete/delete use the generic `/api/v1/objects/task/records` routes; reassignment has its own `/api/v1/sally/tas
  name: Dreamteam Tasks API
  slug: dreamteam-tasks-api
- baseURL: https://api.dreamteamcrm.ai
  baseurl_source: declared
  description: Look up users in your organization. Use these endpoints when you need an owner ID for a record you're creating or updating, when attributing activity to a specific user, or when checking who is on the
  name: Dreamteam Users API
  slug: dreamteam-users-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/dreamteam/agentic-access/dreamteam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dreamteam-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dreamteam/plans/dreamteam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dreamteam-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/rules/dreamteam-rules.yml
  title: ''
  type: Spectral
  url: rules/dreamteam-rules.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/json-ld/dreamteam-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dreamteam-context.jsonld
- group: design
  href: https://artifacts.apis.io/dreamteam/vocabulary/dreamteam-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dreamteam-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dreamteam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/data-model/dreamteam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dreamteam-data-model.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/conventions/dreamteam-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/dreamteam-conventions.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/conventions/dreamteam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dreamteam-conventions.yml
- group: auth
  href: https://artifacts.apis.io/dreamteam/scopes/dreamteam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dreamteam-scopes.yml
- group: operate
  href: https://artifacts.apis.io/dreamteam/lifecycle/dreamteam-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/dreamteam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/lifecycle/dreamteam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dreamteam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/errors/dreamteam-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/dreamteam-error-codes.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/errors/dreamteam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dreamteam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dreamteam/conformance/dreamteam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dreamteam-conformance.yml
- group: other
  href: https://artifacts.apis.io/dreamteam/overlays/dreamteam-crm-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dreamteam-crm-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/dreamteam/llms/dreamteam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dreamteam-llms.txt
- group: build
  href: https://artifacts.apis.io/dreamteam/mcp/dreamteam-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dreamteam-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dreamteam/mcp/dreamteam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dreamteam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dreamteam/well-known/dreamteam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dreamteam-well-known.yml
- group: other
  href: https://artifacts.apis.io/dreamteam/hosts/dreamteam-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dreamteam-hosts.yml
- group: build
  href: https://artifacts.apis.io/dreamteam/integrations/dreamteam-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dreamteam-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dreamteam/vendors/dreamteam-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dreamteam-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dreamteam/authentication/dreamteam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dreamteam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dreamteam/security/dreamteam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dreamteam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.dreamteam.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dreamteam.ai/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dreamteam.ai/api/
- group: operate
  title: ''
  type: Support
  url: https://support.dreamteam.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.dreamteam.ai/blog/introducing-dreamteam
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dreamteam.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dreamteam.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dreamteam.ai/legal/privacy-policy
- group: company
  title: ''
  type: About
  url: https://www.dreamteam.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://www.dreamteam.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dreamteamcrm/
- group: other
  title: ''
  type: X
  url: https://x.com/DreamteamAICRM
created: '2026-12-15'
description: Dreamteam (Dreamteam AI Inc.) is an AI-native CRM for lean B2B sales teams. It captures complete customer context from email, calendar, meetings and connected tools, self-updates contacts, companies, deals, meetings and tasks, and provides AI teammates that research accounts, draft follow-ups, watch the pipeline for risk and handle CRM setup and admin, with the team approving what goes out. It exposes a REST API and a remote MCP server so AI assistants can read and update CRM data. Backed by Accel.
image: https://cdn.prod.website-files.com/6ae71fd0be66c6cfefaf4a84/6b03fe1ab3c0876f14423ce4_dreamteam-og-image-v3-tagline.webp
json_schemas:
- name: ObjectRecord
  property_count: 7
  slug: dreamteam-object-record
- name: PaginationMetadata
  property_count: 6
  slug: dreamteam-pagination-metadata
- name: RecordCreateRequest
  property_count: 1
  slug: dreamteam-record-create-request
- name: RecordUpdateRequest
  property_count: 1
  slug: dreamteam-record-update-request
- name: UserSafe
  property_count: 10
  slug: dreamteam-user-safe
jsonld:
- class_count: 12
  name: Dreamteam Context
  property_count: 61
  slug: dreamteam-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dreamteamcrm.ai over streamable HTTP requiring OAuth; 17 tools listed.
  name: Dreamteam MCP server
  slug: dreamteam-mcp-server
modified: '2026-12-15'
name: Dreamteam
nav: Providers
network: true
overview: 'Dreamteam publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Find Records API, Pipelines API, Records API, and 4 more. Tagged areas include Company, CRM, Sales, Artificial Intelligence, and AI Agents.


  The Dreamteam catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Dreamteam''s developer surface includes authentication, documentation, API reference, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Dreamteam Plans Pricing
  plan_count: 4
  slug: dreamteam-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Dreamteam Rate Limits
  slug: dreamteam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Dreamteam API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 3
  slug: dreamteam-rules
scopes:
- name: Dreamteam Scopes
  scope_count: 2
  slug: dreamteam-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 50.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.07
      facet: regulatory
      mean: 15.1
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.3
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 76.2
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Dreamteam Authentication
  slug: dreamteam-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Dreamteam Domain Security
  slug: dreamteam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: dreamteam-account-call-prep
  slug: dreamteam-account-call-prep
  url: https://artifacts.apis.io/dreamteam/skills/dreamteam-account-call-prep.md
- name: dreamteam-advance-a-deal
  slug: dreamteam-advance-a-deal
  url: https://artifacts.apis.io/dreamteam/skills/dreamteam-advance-a-deal.md
- name: dreamteam-reassign-a-task
  slug: dreamteam-reassign-a-task
  url: https://artifacts.apis.io/dreamteam/skills/dreamteam-reassign-a-task.md
slug: dreamteam
tags:
- Company
- CRM
- Sales
- Artificial Intelligence
- AI Agents
- B2B
- MCP
website: https://www.dreamteam.ai/
---
