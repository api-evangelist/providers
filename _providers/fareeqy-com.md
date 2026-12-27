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
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 0
  name: Fareeqy Agentic Access
  operation_count: 76
  slug: fareeqy-com-agentic-access
  summary_line: 76 operations · 50 acting
api_count: 1
apis:
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: The calling key itself and workspace-wide search.
  name: Fareeqy Account API
  slug: fareeqy-com-account-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Comments on a task list or task, read and written, and the text of files attached to them.
  name: Fareeqy Comments API
  slug: fareeqy-com-comments-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Majlis discussion topics within a project. Ref ids (mjl-); a slug still resolves.
  name: Fareeqy Discussions API
  slug: fareeqy-com-discussions-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Company calendar events. Numeric ids.
  name: Fareeqy Events API
  slug: fareeqy-com-events-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Project files and external links. Numeric ids; the flat delete address takes a fil- ref.
  name: Fareeqy Files API
  slug: fareeqy-com-files-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Folders in a project's files section. Numeric ids.
  name: Fareeqy Folders API
  slug: fareeqy-com-folders-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: A project's assignable people.
  name: Fareeqy Members API
  slug: fareeqy-com-members-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: The company's projects, private ones included.
  name: Fareeqy Projects API
  slug: fareeqy-com-projects-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: Containers that group tasks within a project. Ref ids (lst-); a slug still resolves.
  name: Fareeqy Task lists API
  slug: fareeqy-com-task-lists-api
- baseURL: https://app.fareeqy.com/api/v1
  baseurl_source: declared
  description: The actionable items nested under a task list. Ref ids (tsk-); a slug still resolves.
  name: Fareeqy Tasks API
  slug: fareeqy-com-tasks-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/fareeqy-com/capabilities/fareeqy-com-capability-edges.yml
  title: Fareeqy Business Capability Map
  type: CapabilityMap
  url: capabilities/fareeqy-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fareeqy-com/agentic-access/fareeqy-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fareeqy-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/fareeqy-com/plans/fareeqy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fareeqy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fareeqy-com/rules/fareeqy-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fareeqy-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fareeqy-com/json-ld/fareeqy-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fareeqy-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fareeqy-com/vocabulary/fareeqy-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fareeqy-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fareeqy-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fareeqy-com/data-model/fareeqy-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fareeqy-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fareeqy-com/changelog/fareeqy-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fareeqy-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/fareeqy-com/authentication/fareeqy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fareeqy-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fareeqy-com/errors/fareeqy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fareeqy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fareeqy-com/conformance/fareeqy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fareeqy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fareeqy-com/llms/fareeqy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fareeqy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fareeqy-com/well-known/fareeqy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fareeqy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fareeqy-com/hosts/fareeqy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fareeqy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fareeqy-com/vendors/fareeqy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fareeqy-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fareeqy.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://fareeqy.com/help
- group: auth
  title: ''
  type: Security
  url: https://fareeqy.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fareeqy.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://fareeqy.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://fareeqy.com/release-notes
- group: company
  title: ''
  type: Blog
  url: https://fareeqy.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://fareeqy.com/help/connect-ai-assistant-mcp/en
- group: docs
  title: ''
  type: APIReference
  url: https://fareeqy.com/api/v1/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fareeqy
- group: auth
  href: https://artifacts.apis.io/fareeqy-com/security/fareeqy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fareeqy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fareeqy.com/
created: '2026-11-07'
description: Fareeqy | فريقي هي مساحة عمل عربية لإدارة مشاريع الفرق ومهامها بوضوح، حيث لكل مهمة مسؤول واحد، وموعد واحد، وأولوية واحدة، ويظل تقدّم العمل ظاهرًا. يتيح التطبيق تنظيم المشاريع، تتبع التقدم، وتعاون الفريق بسهولة وبساطة. يبدأ المستخدم مجانًا مع فريقي.
image: https://fareeqy.com/og/fareeqy-og.png
json_schemas:
- name: AccountEnvelope
  property_count: 1
  slug: fareeqy-com-account-envelope
- name: CommentAttachmentEnvelope
  property_count: 1
  slug: fareeqy-com-comment-attachment-envelope
- name: CommentCollection
  property_count: 2
  slug: fareeqy-com-comment-collection
- name: CommentEnvelope
  property_count: 1
  slug: fareeqy-com-comment-envelope
- name: DeletedTask
  property_count: 1
  slug: fareeqy-com-deleted-task
- name: Discussion
  property_count: 8
  slug: fareeqy-com-discussion
- name: Event
  property_count: 11
  slug: fareeqy-com-event
- name: Folder
  property_count: 7
  slug: fareeqy-com-folder
- name: Member
  property_count: 3
  slug: fareeqy-com-member
- name: ProjectFile
  property_count: 14
  slug: fareeqy-com-project-file
- name: Project
  property_count: 12
  slug: fareeqy-com-project
- name: SearchResult
  property_count: 0
  slug: fareeqy-com-search-result
- name: SetTimeSpent
  property_count: 0
  slug: fareeqy-com-set-time-spent
- name: TaskCollection
  property_count: 2
  slug: fareeqy-com-task-collection
- name: TaskEnvelope
  property_count: 1
  slug: fareeqy-com-task-envelope
- name: TaskList
  property_count: 11
  slug: fareeqy-com-task-list
jsonld:
- class_count: 38
  name: Fareeqy Com Context
  property_count: 63
  slug: fareeqy-com-context
layout: provider
modified: '2026-11-07'
name: Fareeqy
nav: Providers
network: true
overview: 'Fareeqy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Comments API, Discussions API, and 7 more. Tagged areas include Project Management, Collaboration, Arabic, Software-as-a-Service, and Productivity.


  The Fareeqy catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fareeqy''s developer surface includes changelog, authentication, support, pricing, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Fareeqy Plans Pricing
  plan_count: 5
  slug: fareeqy-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Fareeqy API Rules
  rule_count: 59
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 5
  slug: fareeqy-com-rules
score:
  band: developing
  composite: 53.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.3
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 39.0
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Fareeqy Authentication
  slug: fareeqy-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fareeqy Domain Security
  slug: fareeqy-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: fareeqy-com-manage-project-lifecycle
  slug: fareeqy-com-manage-project-lifecycle
  url: https://artifacts.apis.io/fareeqy-com/skills/fareeqy-com-manage-project-lifecycle.md
- name: fareeqy-com-manage-task-list
  slug: fareeqy-com-manage-task-list
  url: https://artifacts.apis.io/fareeqy-com/skills/fareeqy-com-manage-task-list.md
- name: fareeqy-com-upload-file
  slug: fareeqy-com-upload-file
  url: https://artifacts.apis.io/fareeqy-com/skills/fareeqy-com-upload-file.md
slug: fareeqy-com
tags:
- Project Management
- Collaboration
- Arabic
- Software-as-a-Service
- Productivity
website: https://fareeqy.com/
---
