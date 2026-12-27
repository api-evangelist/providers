---
access_model:
  confidence: high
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
  - rate-limits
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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 0
  name: Plexe Agentic Access
  operation_count: 116
  slug: plexe-agentic-access
  summary_line: 116 operations · 35 acting
api_count: 2
apis:
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Auth API from Plexe, for auth.
  name: Plexe Auth API
  slug: plexe-auth-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Turn what a traveller types into ranked places and hotels, with the area to search.
  name: Plexe Autosuggest API
  slug: plexe-autosuggest-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Run standard room mapping asynchronously for multiple hotels; seven-day result retention.
  name: Plexe Batches API
  slug: plexe-batches-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Send your own records and search them in your shoppers' words; each result says what it meets, what it doesn't and why.
  name: Plexe Catalogue search API
  slug: plexe-catalogue-search-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Data API from Plexe, for data.
  name: Plexe Data API
  slug: plexe-data-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Database API from Plexe, for database.
  name: Plexe Database API
  slug: plexe-database-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Tell us when a mapping is wrong; the correction is applied to every later call for that hotel.
  name: Plexe Feedback API
  slug: plexe-feedback-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Health API from Plexe, for health.
  name: Plexe Health API
  slug: plexe-health-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Match a supplier's hotel record to one Plexe hotel ID, and look hotels up by supplier ID.
  name: Plexe Hotel mapping API
  slug: plexe-hotel-mapping-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Models API from Plexe, for models.
  name: Plexe Models API
  slug: plexe-models-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The PlexeRestApi API from Plexe, for plexerestapi.
  name: Plexe Plexe Rest API
  slug: plexe-plexerestapi-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Group one hotel's supplier room names into its rooms.
  name: Plexe Room mapping API
  slug: plexe-room-mapping-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: Service status.
  name: Plexe System API
  slug: plexe-system-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Uploads API from Plexe, for uploads.
  name: Plexe Uploads API
  slug: plexe-uploads-api
- baseURL: https://api.plexe.ai/
  baseurl_source: declared
  description: The Usage API from Plexe, for usage.
  name: Plexe Usage API
  slug: plexe-usage-api
- baseURL: https://model.plexe.ai
  baseurl_source: declared
  description: 'Read a hotel photo: room and property attributes, each with a confidence.'
  name: Plexe Vision API
  slug: plexe-vision-api
artifact_total: 37
asyncapis:
- description: ''
  name: Plexe Webhooks
  slug: plexe-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/plexe/well-known/plexe-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/plexe-app-security.txt
- group: agent
  href: https://artifacts.apis.io/plexe/agentic-access/plexe-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plexe-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/plexe/rate-limits/plexe-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plexe-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plexe/plans/plexe-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plexe-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/plexe/rules/plexe-rules.yml
  title: ''
  type: Spectral
  url: rules/plexe-rules.yml
- group: design
  href: https://artifacts.apis.io/plexe/json-ld/plexe-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plexe-context.jsonld
- group: design
  href: https://artifacts.apis.io/plexe/vocabulary/plexe-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plexe-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/plexe/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plexe/asyncapi/plexe-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/plexe-webhooks.yml
- group: design
  href: https://artifacts.apis.io/plexe/data-model/plexe-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plexe-data-model.yml
- group: design
  href: https://artifacts.apis.io/plexe/conventions/plexe-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/plexe-conventions.yml
- group: design
  href: https://artifacts.apis.io/plexe/conventions/plexe-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plexe-conventions.yml
- group: design
  href: https://artifacts.apis.io/plexe/lifecycle/plexe-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/plexe-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/plexe/errors/plexe-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/plexe-error-codes.yml
- group: design
  href: https://artifacts.apis.io/plexe/errors/plexe-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/plexe-problem-types.yml
- group: design
  href: https://artifacts.apis.io/plexe/conformance/plexe-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plexe-conformance.yml
- group: other
  href: https://artifacts.apis.io/plexe/overlays/plexe-models-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/plexe-models-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/plexe/llms/plexe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plexe-llms.txt
- group: other
  href: https://artifacts.apis.io/plexe/a2a/plexe-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/plexe-a2a.yml
- group: build
  href: https://artifacts.apis.io/plexe/mcp/plexe-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/plexe-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/plexe/mcp/plexe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plexe-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plexe/well-known/plexe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plexe-well-known.yml
- group: other
  href: https://artifacts.apis.io/plexe/hosts/plexe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plexe-hosts.yml
- group: build
  href: https://artifacts.apis.io/plexe/integrations/plexe-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plexe-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plexe/vendors/plexe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plexe-vendors.yml
- group: build
  href: https://artifacts.apis.io/plexe/packages/plexe-packages.yml
  title: ''
  type: SDKs
  url: packages/plexe-packages.yml
- group: build
  href: https://artifacts.apis.io/plexe/packages/plexe-packages.yml
  title: ''
  type: Packages
  url: packages/plexe-packages.yml
- group: auth
  href: https://artifacts.apis.io/plexe/authentication/plexe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plexe-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plexe/security/plexe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plexe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plexe.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plexe.ai/pages/introduction/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.plexe.ai/pages/platform/reference/introduction
- group: start
  title: ''
  type: DeveloperPortal
  url: https://sandbox.plexe.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.plexe.ai/pages/library/tutorials/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plexe-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/plexe-ai/plexe
- group: commercial
  title: ''
  type: Pricing
  url: https://plexe.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sandbox.plexe.ai/signup
- group: start
  title: ''
  type: Login
  url: https://sandbox.plexe.ai/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.plexe.ai/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/SefZDepGMv
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plexe.ai/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plexe.ai/privacy-policy
- group: company
  title: ''
  type: Careers
  url: https://plexe.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plexe-ai/
- group: other
  title: ''
  type: X
  url: https://x.com/PlexeAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plexe.ai/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://plexe.ai/data-processing-agreement
- group: operate
  title: ''
  type: IncidentNotification
  url: https://plexe.ai/data-processing-agreement
created: '2026-12-23'
description: Plexe (Plexe AI, YC X25) builds production AI for the enterprise - custom agents, models and evaluation delivered into a customer's own environment - and sells Plexe Models, specialist travel models such as the mlr-1 room-mapping model, hotel matching, autosuggest, hotel-photo vision and catalogue search, behind a bearer-key REST API at model.plexe.ai. It also documents the Plexe Platform REST API at api.plexe.ai for building and deploying machine learning models from natural language, and publishes the open-source plexe Python library.
image: https://plexe.ai/_ploy_static/favicon-1da9fae5ba7671346de4be59aa19eb4241de321956ec996d6cda2ba0c3a86374.png
json_schemas:
- name: CatalogueSearchResponse
  property_count: 10
  slug: plexe-catalogue-search-response
- name: Empty Schema
  property_count: 0
  slug: plexe-empty
- name: Nearby
  property_count: 4
  slug: plexe-nearby
- name: Place
  property_count: 18
  slug: plexe-place
- name: RoomMappingRequest
  property_count: 13
  slug: plexe-room-mapping-request
- name: RoomMapping
  property_count: 18
  slug: plexe-room-mapping
- name: RoomsRequest
  property_count: 9
  slug: plexe-rooms-request
jsonld:
- class_count: 117
  name: Plexe Context
  property_count: 318
  slug: plexe-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.plexe.ai over streamable HTTP; 3 tools listed.
  name: Plexe MCP servers
  slug: plexe-documentation
modified: '2026-12-23'
name: Plexe
nav: Providers
network: true
overview: 'Plexe publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Auth API, Autosuggest API, Batches API, and 13 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, AI Agents, and Travel.


  The Plexe catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Plexe''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, signup flow, support, and 42 more developer resources.'
plans:
- name: Plexe Plans Pricing
  plan_count: 3
  slug: plexe-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Plexe Rate Limits
  slug: plexe-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Plexe API Rules
  rule_count: 45
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 9
  slug: plexe-rules
score:
  band: strong
  composite: 65.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.22
  coverage:
    artifact_dirs: 28
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.9
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Plexe Authentication
  slug: plexe-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Plexe Domain Security
  slug: plexe-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: plexe-batch-room-mapping
  slug: plexe-batch-room-mapping
  url: https://artifacts.apis.io/plexe/skills/plexe-batch-room-mapping.md
- name: plexe-catalogue-search
  slug: plexe-catalogue-search
  url: https://artifacts.apis.io/plexe/skills/plexe-catalogue-search.md
- name: plexe-hotel-matching
  slug: plexe-hotel-matching
  url: https://artifacts.apis.io/plexe/skills/plexe-hotel-matching.md
- name: plexe-report-feedback
  slug: plexe-report-feedback
  url: https://artifacts.apis.io/plexe/skills/plexe-report-feedback.md
- name: plexe-room-mapping
  slug: plexe-room-mapping
  url: https://artifacts.apis.io/plexe/skills/plexe-room-mapping.md
slug: plexe
tags:
- Company
- Artificial Intelligence
- Machine Learning
- AI Agents
- Travel
- Hotels
- Room Mapping
website: https://plexe.ai
---
