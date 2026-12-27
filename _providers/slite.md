---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Slite Agentic Access
  operation_count: 25
  slug: slite-agentic-access
  summary_line: 25 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Ask API from Slite — 2 operation(s) for ask.
  name: Slite Ask API
  slug: slite-ask-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Groups API from Slite — 2 operation(s) for groups.
  name: Slite Groups API
  slug: slite-groups-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Knowledge Management API from Slite — 4 operation(s) for knowledge management.
  name: Slite Knowledge Management API
  slug: slite-knowledge-management-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Me API from Slite — 1 operation(s) for me.
  name: Slite Me API
  slug: slite-me-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Notes API from Slite — 8 operation(s) for notes.
  name: Slite Notes API
  slug: slite-notes-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Search Notes API from Slite — 1 operation(s) for search notes.
  name: Slite Search Notes API
  slug: slite-search-notes-api
- baseURL: https://api.slite.com/v1
  baseurl_source: declared
  description: The Users API from Slite — 2 operation(s) for users.
  name: Slite Users API
  slug: slite-users-api
artifact_total: 82
collections:
- collection_type: open
  name: Public Slite api Ask API
  slug: open-slite-ask-api
- collection_type: open
  name: Public Slite api Ask Groups API
  slug: open-slite-groups-api
- collection_type: open
  name: Public Slite api Ask Knowledge Management API
  slug: open-slite-knowledge-management-api
- collection_type: open
  name: Public Slite api Ask Me API
  slug: open-slite-me-api
- collection_type: open
  name: Public Slite api Ask Notes API
  slug: open-slite-notes-api
- collection_type: open
  name: Public Slite api Ask Search Notes API
  slug: open-slite-search-notes-api
- collection_type: open
  name: Public Slite api Ask Users API
  slug: open-slite-users-api
common:
- group: other
  href: https://artifacts.apis.io/slite/capabilities/slite-capability-edges.yml
  title: Slite Business Capability Map
  type: CapabilityMap
  url: capabilities/slite-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.slite.com/
- group: agent
  href: https://artifacts.apis.io/slite/agentic-access/slite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/slite/security/slite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slite-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/slite/authentication/slite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slite-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://developers.slite.com/
- group: docs
  title: ''
  type: OpenAPI
  url: https://api.slite.com/openapi.json
- group: auth
  title: ''
  type: Authentication
  url: https://developers.slite.com/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sliteteam
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/sliteteam/slite-api-js-examples
- group: company
  title: ''
  type: Blog
  url: https://slite.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://slite.com/changelog
- group: operate
  title: ''
  type: Status
  url: https://status.slite.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/slitehq
- group: other
  title: ''
  type: X
  url: https://twitter.com/slitehq
- group: commercial
  href: https://artifacts.apis.io/slite/plans/slite-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/slite-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/slite/rate-limits/slite-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/slite-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/slite/finops/slite-finops.yml
  title: ''
  type: FinOps
  url: finops/slite-finops.yml
created: '2026-06-13'
description: Slite is a collaborative documentation and knowledge base platform with a REST API for managing notes, channels, documents, templates, and team knowledge bases. It enables asynchronous work through AI-powered search, document creation, and automated knowledge management workflows. The Slite Public API provides programmatic access to workspaces using Bearer token authentication and follows the OpenAPI v3.0 standard.
examples:
- key_count: 4
  name: Ask
  slug: ask
- key_count: 4
  name: Createnote
  slug: createNote
- key_count: 4
  name: Delete Index
  slug: delete-index
- key_count: 4
  name: Flagnoteasoutdated
  slug: flagNoteAsOutdated
- key_count: 4
  name: Getgroupbyid
  slug: getGroupById
- key_count: 4
  name: Getnotebyid
  slug: getNoteById
- key_count: 4
  name: Getnotechildren
  slug: getNoteChildren
- key_count: 4
  name: Getuserbyid
  slug: getUserById
- key_count: 4
  name: Index
  slug: index
- key_count: 4
  name: List Index
  slug: list-index
- key_count: 4
  name: Listnotes
  slug: listNotes
- key_count: 4
  name: Me
  slug: me
- key_count: 4
  name: Searchgroups
  slug: searchGroups
- key_count: 4
  name: Searchnotes
  slug: searchNotes
- key_count: 4
  name: Searchusers
  slug: searchUsers
- key_count: 4
  name: Updatenote
  slug: updateNote
- key_count: 4
  name: Updatenotearchivedstate
  slug: updateNoteArchivedState
- key_count: 4
  name: Updatenoteowner
  slug: updateNoteOwner
- key_count: 4
  name: Verifynote
  slug: verifyNote
finops:
- has_sources: false
  method: generated
  name: Slite Finops
  primary_unit: ''
  service_category: ''
  slug: slite-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/slite.png
json_schemas:
- name: AnswerAndSources
  property_count: 2
  slug: AnswerAndSources
- name: AskDisabledError
  property_count: 5
  slug: AskDisabledError
- name: AskQuotaExceededError
  property_count: 7
  slug: AskQuotaExceededError
- name: AskRateLimitedError
  property_count: 5
  slug: AskRateLimitedError
- name: DeletedNoteResult
  property_count: 0
  slug: DeletedNoteResult
- name: ExportedNote
  property_count: 2
  slug: ExportedNote
- name: FieldErrors
  property_count: 0
  slug: FieldErrors
- name: Group
  property_count: 3
  slug: Group
- name: Html
  property_count: 0
  slug: Html
- name: KnowledgeManagementFirst
  property_count: 0
  slug: KnowledgeManagementFirst
- name: ListHitsPerPage
  property_count: 0
  slug: ListHitsPerPage
- name: ListNotesOrderBy
  property_count: 0
  slug: ListNotesOrderBy
- name: ListPage
  property_count: 0
  slug: ListPage
- name: ListResult
  property_count: 3
  slug: ListResult
- name: Markdown
  property_count: 0
  slug: Markdown
- name: Me
  property_count: 4
  slug: Me
- name: Note
  property_count: 14
  slug: Note
- name: NoteContentFormat
  property_count: 0
  slug: NoteContentFormat
- name: NoteOwner
  property_count: 2
  slug: NoteOwner
- name: NoteWithContent
  property_count: 1
  slug: NoteWithContent
- name: ObjectType
  property_count: 0
  slug: ObjectType
- name: PaginatedGroups
  property_count: 4
  slug: PaginatedGroups
- name: PaginatedNotes
  property_count: 4
  slug: PaginatedNotes
- name: PaginatedUsers
  property_count: 4
  slug: PaginatedUsers
- name: PublicApiAuthError
  property_count: 2
  slug: PublicApiAuthError
- name: PublicApiDisabledError
  property_count: 2
  slug: PublicApiDisabledError
- name: PublicApiError
  property_count: 2
  slug: PublicApiError
- name: PublicApiFieldValidationError
  property_count: 3
  slug: PublicApiFieldValidationError
- name: PublicApiNotFoundError
  property_count: 2
  slug: PublicApiNotFoundError
- name: PublicApiRateLimitError
  property_count: 2
  slug: PublicApiRateLimitError
- name: PublicApiReviewState
  property_count: 0
  slug: PublicApiReviewState
- name: Record_string.unknown_
  property_count: 0
  slug: Record_string.unknown_
- name: SearchNoteHit
  property_count: 11
  slug: SearchNoteHit
- name: SearchNoteHitsPerPage
  property_count: 0
  slug: SearchNoteHitsPerPage
- name: SearchNotePage
  property_count: 0
  slug: SearchNotePage
- name: SearchNoteResult
  property_count: 3
  slug: SearchNoteResult
- name: SearchNoteType
  property_count: 0
  slug: SearchNoteType
- name: Source
  property_count: 5
  slug: Source
- name: User
  property_count: 6
  slug: User
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 30
  name: context Context
  property_count: 0
  slug: context
layout: provider
mcp_servers:
- description: Remote MCP server at api.slite.com over HTTP.
  name: Slite MCP Server
  slug: slite
modified: '2026-06-13'
name: Slite
nav: Providers
network: true
overview: 'Slite publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Ask API, Groups API, Knowledge Management API, and 4 more. Tagged areas include Documentation, Knowledge Base, Collaboration, Notes, and Team.


  The Slite catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Slite''s developer surface includes authentication, documentation, engineering blog, changelog, status page, and 13 more developer resources.'
plans:
- name: Slite Plans Pricing
  plan_count: 3
  slug: slite-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Slite Rate Limits
  slug: slite-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Slite — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: slite-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 75.1
    developer_ergonomics: 17.4
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 33.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/slite/slite-2026-06-20T194030.png
security:
- kind: authentication
  name: Slite Authentication
  slug: slite-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slite Domain Security
  slug: slite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: slite
tags:
- Documentation
- Knowledge Base
- Collaboration
- Notes
- Team
- Asynchronous Work
- Artificial Intelligence
- Search
- Knowledge Management
website: https://www.slite.com/
---
