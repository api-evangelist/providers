---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 46
  human_in_the_loop: 1
  name: EasyContent Agentic Access
  operation_count: 82
  slug: easycontent-io-agentic-access
  summary_line: 82 operations · 46 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: The earlier read-only /api/v2/content API for pulling content out of EasyContent, superseded by API v3 and kept documented for existing integrations. It has no rate limit.
  name: EasyContent Content Delivery API (legacy)
  slug: content-delivery-api-legacy
- description: Remote MCP server over Streamable HTTP that gives AI assistants tools to read projects and templates, create and update content items, suggest edits as tracked changes, comment, manage briefs, version
  name: EasyContent MCP Server
  slug: easycontent-mcp-server
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: 'Your key, your account, and the projects that the key can use. Start with `GET /auth`: it gives the IDs of your projects.'
  name: EasyContent Account and projects API
  slug: easycontent-io-account-and-projects-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: Planned content that is not a content item yet. When a person claims a brief, it becomes a content item with the same ID.
  name: EasyContent Briefs API
  slug: easycontent-io-briefs-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: Comments on an item, on a field or on marked text, with their replies. Add, reply, resolve, reopen and delete. A mention sends the same notification as in the editor.
  name: EasyContent Comments API
  slug: easycontent-io-comments-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The pages and posts of a project. Read an item with all its fields, create items from a template or a custom structure, change the details of an item and its place in the sitemap, and delete items. Fi
  name: EasyContent Content items API
  slug: easycontent-io-content-items-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The tabs and fields of an item with a custom structure. Add, rename, move, duplicate and delete tabs. Add, change, move and delete fields. An item with a template gets 422.
  name: EasyContent Custom Structure API
  slug: easycontent-io-custom-structure-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: Change the text of an item. `PATCH …/fields` replaces values at once. `POST …/suggestions` adds tracked changes that a person accepts or rejects in the editor. Before you write, read the item with `ma
  name: EasyContent Fields and suggestions API
  slug: easycontent-io-fields-and-suggestions-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: 'The file library of the project: Files & Media in the app. Find a file, see the items that use it, add a file from a URL or as an upload, and delete a file. You manage the folders of the library in th'
  name: EasyContent Files API
  slug: easycontent-io-files-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: 'Folders group the items in the sitemap of the project. There is no endpoint for one folder: create and update return the folder.'
  name: EasyContent Folders API
  slug: easycontent-io-folders-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: 'Status history gives each stay of an item in a status. Activity gives the feed of the project dashboard: status changes, assignments, share links and deletes.'
  name: EasyContent History and activity API
  slug: easycontent-io-history-and-activity-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The link that lets a person without an account, for example a client, open an item. Set what they can do with it, or close it.
  name: EasyContent Share links API
  slug: easycontent-io-share-links-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: Labels for items. Tags are flat. A category can have a parent category. A create with the name of a tag that exists returns that tag. Letter case and spaces at the start and the end of the name are ig
  name: EasyContent Tags and categories API
  slug: easycontent-io-tags-and-categories-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The templates of the project, with their tabs and the definition of each field. Use the field IDs when you create an item or write its fields.
  name: EasyContent Templates API
  slug: easycontent-io-templates-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The users of the project, with their role, the statuses that each one can be assigned to, and the handle to mention them in a comment. No email addresses.
  name: EasyContent Users API
  slug: easycontent-io-users-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The saved versions of an item, as in the app. List and read versions, compare two versions or a version with the current content, save and name a version, and restore a version.
  name: EasyContent Versions API
  slug: easycontent-io-versions-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The statuses of the project, status changes, and the assignees and due date of each status. A status change and an assignment send the same emails as in the editor.
  name: EasyContent Workflow and assignments API
  slug: easycontent-io-workflow-and-assignments-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: These endpoints are for the EasyContent app on Zapier. Zapier uses them to check the key, to fill the lists of a Zap (projects, content items, statuses, templates, categories, and the users that can b
  name: EasyContent Zapier API
  slug: easycontent-io-zapier-api
- baseURL: https://easycontent.io/api/v3
  baseurl_source: declared
  description: The style guides of the project, with their full text in HTML.
  name: EasyContent Styleguides API
  slug: easycontent-io-styleguides-api
artifact_total: 39
asyncapis:
- description: ''
  name: Easycontent Io Webhooks
  slug: easycontent-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/easycontent-io/agentic-access/easycontent-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/easycontent-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/easycontent-io/rate-limits/easycontent-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/easycontent-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/easycontent-io/plans/easycontent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/easycontent-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/rules/easycontent-io-rules.yml
  title: ''
  type: Spectral
  url: rules/easycontent-io-rules.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/json-ld/easycontent-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/easycontent-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/easycontent-io/vocabulary/easycontent-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/easycontent-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/easycontent-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/asyncapi/easycontent-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/easycontent-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/data-model/easycontent-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/easycontent-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/conventions/easycontent-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/easycontent-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/conventions/easycontent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/easycontent-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://easycontent.io/security-and-backups
- group: auth
  href: https://artifacts.apis.io/easycontent-io/security/easycontent-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/easycontent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/easycontent-io/scopes/easycontent-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/easycontent-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/lifecycle/easycontent-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/easycontent-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/errors/easycontent-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/easycontent-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/easycontent-io/conformance/easycontent-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/easycontent-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/easycontent-io/llms/easycontent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/easycontent-io-llms.txt
- group: build
  href: https://artifacts.apis.io/easycontent-io/mcp/easycontent-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/easycontent-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/easycontent-io/mcp/easycontent-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/easycontent-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/easycontent-io/well-known/easycontent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/easycontent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/easycontent-io/hosts/easycontent-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/easycontent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/easycontent-io/integrations/easycontent-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/easycontent-io-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/easycontent-io/packages/easycontent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/easycontent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/easycontent-io/packages/easycontent-io-packages.yml
  title: ''
  type: Packages
  url: packages/easycontent-io-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://easycontent.io/api/reference#tag-group/getting-started
- group: auth
  href: https://artifacts.apis.io/easycontent-io/authentication/easycontent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/easycontent-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/easycontent-io/security/easycontent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/easycontent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://easycontent.io/
- group: docs
  title: ''
  type: APIReference
  url: https://easycontent.io/api/reference
- group: docs
  title: ''
  type: Documentation
  url: https://easycontent.io/help
- group: operate
  title: ''
  type: Support
  url: https://easycontent.io/help
- group: company
  title: ''
  type: Blog
  url: https://easycontent.io/resources/
- group: commercial
  title: ''
  type: Pricing
  url: https://easycontent.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://easycontent.io/signup
- group: start
  title: ''
  type: Login
  url: https://easycontent.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://easycontent.io/user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://easycontent.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://easycontent.io/security-and-backups
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://easycontent.io/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://easycontent.io/dpa
created: '2026-12-24'
description: 'EasyContent is a content workflow and approval platform for website projects: teams plan pages in a sitemap-style hierarchy, write copy in structured templates, collaborate in real time, and route each page through a configurable approval workflow with clients and stakeholders reviewing through share links. It publishes a REST API (v3, read and write) on Studio and above, a legacy read-only Content Delivery API, webhooks for workflow events, and a remote MCP server that lets Claude, ChatGPT, Gemini, Cursor and other assistants build, edit and move pages through the workflow.'
image: https://easycontent.io/themes/basic/images/og/easycontent-og-share.png
json_schemas:
- name: ContentItem
  property_count: 27
  slug: easycontent-io-content-item
- name: Field
  property_count: 21
  slug: easycontent-io-field
- name: File
  property_count: 11
  slug: easycontent-io-file
- name: StructureFieldUpdate
  property_count: 12
  slug: easycontent-io-structure-field-update
- name: VersionDetail
  property_count: 9
  slug: easycontent-io-version-detail
- name: Version
  property_count: 8
  slug: easycontent-io-version
jsonld:
- class_count: 67
  name: Easycontent Io Context
  property_count: 132
  slug: easycontent-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.easycontent.io over streamable HTTP requiring OAuth; 44 tools listed.
  name: EasyContent
  slug: easycontent
modified: '2026-12-25'
name: EasyContent
nav: Providers
network: true
overview: 'EasyContent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account and projects API, Briefs API, Comments API, and 16 more. Tagged areas include Company, Content Management, Content Workflow, Approvals, and Collaboration.


  The EasyContent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  EasyContent''s developer surface includes getting-started guide, authentication, API reference, documentation, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: EasyContent Plans Pricing
  plan_count: 5
  slug: easycontent-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 3
  name: EasyContent Rate Limits
  slug: easycontent-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: EasyContent API Rules
  rule_count: 65
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 12
  slug: easycontent-io-rules
scopes:
- name: EasyContent Scopes
  scope_count: 1
  slug: easycontent-io-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 66.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.27
      facet: regulatory
      mean: 15.1
      score: 50.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.4
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 80.9
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 50.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: EasyContent Authentication
  slug: easycontent-io-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: EasyContent Domain Security
  slug: easycontent-io-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: EasyContent Vulnerability Disclosure
  slug: easycontent-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: apply-client-feedback-safely
  slug: easycontent-io-apply-client-feedback-safely
  url: https://artifacts.apis.io/easycontent-io/skills/easycontent-io-apply-client-feedback-safely.md
- name: pull-approved-copy-for-a-build
  slug: easycontent-io-pull-approved-copy-for-a-build
  url: https://artifacts.apis.io/easycontent-io/skills/easycontent-io-pull-approved-copy-for-a-build.md
- name: send-pages-for-client-review
  slug: easycontent-io-send-pages-for-client-review
  url: https://artifacts.apis.io/easycontent-io/skills/easycontent-io-send-pages-for-client-review.md
slug: easycontent-io
tags:
- Company
- Content Management
- Content Workflow
- Approvals
- Collaboration
- Marketing
- MCP
- Webhook
website: https://easycontent.io/
---
