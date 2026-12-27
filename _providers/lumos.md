---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: Lumos Agentic Access
  operation_count: 89
  slug: lumos-agentic-access
  summary_line: 89 operations · 44 acting
api_count: 2
apis:
- description: The Lumos Connector SDK allows developers to build custom connectors that integrate third-party applications with the Lumos platform, enabling automated provisioning, deprovisioning, and access manage
  name: Lumos Connector SDK
  slug: connector-sdk
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The Tasks API from Lumos — 8 operation(s) for tasks.
  name: Lumos Tasks API
  phrasing_intents:
  - id: list_tasks_tasks_get
    intent: List tasks assigned to me
    question: Which approval tasks are waiting for my review?
  - id: get_task_tasks__task_id__get
    intent: Get a task
    question: What are the details of a specific task?
  - id: get_task_actions_tasks__task_id__actions_get
    intent: List the actions a task can take
    question: What can I do with a given task, like approve or dismiss it?
  - id: perform_task_action_tasks__task_id__perform_action_post
    intent: Perform a custom action on a task
    question: How do I take a workflow-specific action on a task that isn't approve or deny?
  - id: reassign_task_tasks__task_id__reassign_post
    intent: Reassign a task to someone else
    question: How do I hand a task over to a colleague?
  - id: add_task_comment_tasks__task_id__comments_post
    intent: Comment on a task
    question: Can I leave a note on a task for my colleagues?
  - id: complete_task_tasks__task_id__complete_post
    intent: Complete a task
    question: How do I approve an access request task?
  - id: dismiss_task_tasks__task_id__dismiss_post
    intent: Dismiss a task
    question: How do I deny an access request?
  phrasing_ops: 8
  slug: lumos-tasks-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: Create and manage access review campaigns — scheduled reviews of who has access to what across your connected apps. **Typical workflow for creating a review:** 1. `GET /apps` — find the domain app UUI
  name: Lumos Access Reviews API
  phrasing_intents:
  - id: createAccessReview
    intent: Create an access review
    question: How do I start an access review that reviews specific apps?
  - id: listAccessReviews
    intent: List access reviews
    question: Which access reviews exist in my organization?
  - id: addAppsToAccessReview
    intent: Add apps to an access review
    question: How do I add more apps to an access review after it starts?
  - id: deleteAccessReview
    intent: Delete an access review
    question: How do I soft-delete an access review campaign?
  - id: getAccessReview
    intent: Get an access review
    question: What is the status of a particular access review?
  - id: updateAccessReview
    intent: Update an access review
    question: Can I change the deadline on an access review that is already in progress?
  - id: deleteAccessReviewApp
    intent: Remove an app from an access review
    question: How do I remove an app from an access review?
  - id: getScopeOptions
    intent: Get scope filter options for an app
    question: What scope filters can I apply to a domain app in an access review?
  phrasing_ops: 8
  slug: lumos-access-reviews-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The Core API from Lumos — 27 operation(s) for core.
  name: Lumos Core API
  phrasing_intents:
  - id: listApps
    intent: List the company's connected apps
    question: Which apps are connected to our company in Lumos?
  - id: createApp
    intent: Create or connect an app
    question: How do I connect an integration app like Okta?
  - id: getAppCategories
    intent: List app categories
    question: What categories can I choose when creating an app?
  - id: getApp
    intent: Get an app
    question: How do I look up one app by its ID?
  - id: updateApp
    intent: Update an app's metadata
    question: Can I change the description of an app I created?
  - id: reconnectApp
    intent: Reconnect an app's credentials
    question: How do I rotate the credentials on an integration app?
  - id: disconnectApp
    intent: Disconnect an app
    question: How do I disconnect an integration app?
  - id: getAppSettings
    intent: Get an app's App Store settings
    question: What request instructions and redirect URL are set on an app?
  phrasing_ops: 36
  slug: lumos-core-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The Integration Webhooks API from Lumos — 2 operation(s) for integration webhooks.
  name: Lumos Integration Webhooks API
  phrasing_intents:
  - id: processAirbaseMilestoneEvent
    intent: Handle an Airbase purchase request approved event
    question: How does Airbase notify Lumos when a purchase request is approved?
  - id: process_vendr_request_completed_webhooks_vendr_request_completed__domain_app_uuid__post
    intent: Handle a Vendr request completed event
    question: How does Vendr tell Lumos a request has been completed?
  phrasing_ops: 2
  slug: lumos-integration-webhooks-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: Knowledge entries are the documents and notes Lumos agents draw on when they answer access questions. Each entry carries a title, body, tags, and product scopes, plus an optional file attachment. Beca
  name: Lumos Knowledge API
  phrasing_intents:
  - id: listKnowledgeContext
    intent: List knowledge entries
    question: Which knowledge entries exist in my domain?
  - id: createKnowledgeContext
    intent: Create a knowledge entry
    question: How do I add a new knowledge article to my domain?
  - id: getKnowledgeContext
    intent: Get a knowledge entry
    question: How do I read one knowledge entry by ID?
  - id: updateKnowledgeContext
    intent: Update a knowledge entry
    question: How do I edit the content of an existing knowledge entry?
  - id: deleteKnowledgeContext
    intent: Archive a knowledge entry
    question: How do I archive a knowledge entry?
  phrasing_ops: 5
  slug: lumos-knowledge-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The Lifecycle Management API from Lumos — 3 operation(s) for lifecycle management.
  name: Lumos Lifecycle Management API
  phrasing_intents:
  - id: createUserOffboarding
    intent: Offboard a user
    question: How do I offboard a user from my app?
  - id: getUserOffboarding
    intent: Get a user offboarding
    question: Has a user's offboarding finished?
  - id: cancelUserOffboarding
    intent: Cancel a user offboarding
    question: Can I stop a scheduled user offboarding?
  phrasing_ops: 3
  slug: lumos-lifecycle-management-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Meta API from Lumos — 2 operation(s) for meta.
  name: Lumos Meta API
  phrasing_intents:
  - id: LumosArt.
    intent: Get Lumos ASCII art
    question: Can I fetch the Lumos ASCII art to test the API?
  - id: LumosLivenessCheck
    intent: Check the API's git revision
    question: Which git revision is the API running?
  phrasing_ops: 2
  slug: lumos-meta-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The Vendor Management API from Lumos — 4 operation(s) for vendor management.
  name: Lumos Vendor Management API
  phrasing_intents:
  - id: listVendorAgreements
    intent: List vendor agreements
    question: Which vendor agreements does my company have?
  - id: updateVendorAgreementCustomAttribute
    intent: Update a vendor agreement custom attribute
    question: How do I change a custom field on a vendor agreement?
  - id: createFoundDocument
    intent: Upload a newly discovered vendor document
    question: How do I upload a new order form or quote for review?
  - id: createOrder
    intent: Upload a new vendor order
    question: How do I upload a new order form to Lumos?
  phrasing_ops: 4
  slug: lumos-vendor-management-api
- baseURL: https://api.lumos.com
  baseurl_source: declared
  description: The App Store API from Lumos — 11 operation(s) for app store.
  name: Lumos App Store API
  phrasing_intents:
  - id: get_appstore_permissions_for_app_appstore_apps__app_id__requestable_permissions_get
    intent: List an app's requestable permissions
    question: Which permissions can my app request in the AppStore?
  - id: get_appstore_permissions_appstore_requestable_permissions_get
    intent: List all requestable permissions
    question: What permissions can any app request across the AppStore?
  - id: create_appstore_requestable_permission_appstore_requestable_permissions_post
    intent: Create a requestable permission for an app
    question: How do I add a new permission that users can request for my app?
  - id: get_appstore_permission_appstore_requestable_permissions__permission_id__get
    intent: Get a requestable permission
    question: What request config does a particular requestable permission have?
  - id: update_appstore_permission_appstore_requestable_permissions__permission_id__patch
    intent: Update a requestable permission
    question: How do I rename an existing requestable permission?
  - id: delete_appstore_permission_appstore_requestable_permissions__permission_id__delete
    intent: Delete a requestable permission
    question: Can I delete a requestable permission that is not a native permission?
  - id: get_appstore_pre_approval_rules_for_app_appstore_pre_approval_rules_get
    intent: List an app's pre-approval rules
    question: What pre-approval rules apply to a particular app?
  - id: create_pre_approval_rule_appstore_pre_approval_rules_post
    intent: Create a pre-approval rule
    question: How do I pre-approve certain users for an app?
  phrasing_ops: 21
  slug: lumos-app-store-api
artifact_total: 39
asyncapis:
- description: ''
  name: Lumos Webhooks
  slug: lumos-webhooks
collections:
- collection_type: open
  name: Lumos REST AccessPolicies API
  slug: open-lumos-accesspolicies-api
- collection_type: open
  name: Lumos REST AccessPolicies AccessRequests API
  slug: open-lumos-accessrequests-api
- collection_type: open
  name: Lumos REST AccessPolicies Accounts API
  slug: open-lumos-accounts-api
- collection_type: open
  name: Lumos REST AccessPolicies Activity API
  slug: open-lumos-activity-api
- collection_type: open
  name: Lumos REST AccessPolicies Apps API
  slug: open-lumos-apps-api
- collection_type: open
  name: Lumos REST AccessPolicies AppStore API
  slug: open-lumos-appstore-api
- collection_type: open
  name: Lumos REST AccessPolicies Groups API
  slug: open-lumos-groups-api
- collection_type: open
  name: Lumos REST AccessPolicies PreApprovalRules API
  slug: open-lumos-preapprovalrules-api
- collection_type: open
  name: Lumos REST AccessPolicies Tasks API
  slug: open-lumos-tasks-api
- collection_type: open
  name: Lumos REST AccessPolicies Users API
  slug: open-lumos-users-api
- collection_type: open
  name: Lumos REST AccessPolicies Utility API
  slug: open-lumos-utility-api
- collection_type: open
  name: Lumos REST AccessPolicies Vendors API
  slug: open-lumos-vendors-api
- collection_type: open
  name: Lumos REST AccessPolicies Webhooks API
  slug: open-lumos-webhooks-api
- collection_type: open
  name: Lumos REST API
  slug: open-lumos
common:
- group: other
  href: https://artifacts.apis.io/lumos/capabilities/lumos-capability-edges.yml
  title: Lumos Business Capability Map
  type: CapabilityMap
  url: capabilities/lumos-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/lumos/agentic-access/lumos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lumos/security/lumos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumos-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lumos/authentication/lumos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumos-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.lumos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.lumos.com/
- group: operate
  title: ''
  type: Support
  url: https://support.lumos.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.lumos.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.lumos.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.lumosidentity.com/
- group: start
  title: ''
  type: Signup
  url: https://www.lumos.com/demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/teamlumos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lumosidentity
- group: build
  title: ''
  type: CLI
  url: https://developers.lumos.com/docs/cli
- group: build
  title: ''
  type: Integrations
  url: https://www.lumos.com/integrations
- group: agent
  title: ''
  type: LlmsText
  url: https://developers.lumos.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lumos.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.lumos.com/reference/lumos-api
- group: operate
  title: ''
  type: Roadmap
  url: https://developers.lumos.com/page/public-roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lumos.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumos.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lumos.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.lumos.com/
- group: agent
  href: https://artifacts.apis.io/lumos/mcp/lumos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lumos-mcp.yml
- group: build
  href: https://artifacts.apis.io/lumos/mcp/lumos-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lumos-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/lumos/scopes/lumos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lumos-scopes.yml
- group: agent
  href: https://artifacts.apis.io/lumos/well-known/lumos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumos-well-known.yml
- group: build
  href: https://artifacts.apis.io/lumos/packages/lumos-packages.yml
  title: ''
  type: Packages
  url: packages/lumos-packages.yml
- group: build
  href: https://artifacts.apis.io/lumos/packages/lumos-packages.yml
  title: ''
  type: SDKs
  url: packages/lumos-packages.yml
- group: build
  href: https://artifacts.apis.io/lumos/cli/lumos-cli.yml
  title: ''
  type: CLI
  url: cli/lumos-cli.yml
- group: agent
  href: https://artifacts.apis.io/lumos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumos/conventions/lumos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lumos-conventions.yml
- group: design
  href: https://artifacts.apis.io/lumos/errors/lumos-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumos-error-codes.yml
- group: design
  href: https://artifacts.apis.io/lumos/data-model/lumos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumos-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumos/lifecycle/lumos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lumos-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/lumos/changelog/lumos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lumos-changelog.yml
- group: design
  href: https://artifacts.apis.io/lumos/conformance/lumos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumos-conformance.yml
- group: design
  href: https://artifacts.apis.io/lumos/asyncapi/lumos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lumos-webhooks.yml
- group: other
  href: https://artifacts.apis.io/lumos/overlays/lumos-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lumos-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/lumos/llms/lumos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumos-llms.txt
- group: operate
  href: https://artifacts.apis.io/lumos/rate-limits/lumos-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lumos-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lumos/plans/lumos-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumos-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/lumos/finops/lumos-finops.yml
  title: ''
  type: FinOps
  url: finops/lumos-finops.yml
- group: other
  href: https://artifacts.apis.io/lumos/privacy/lumos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lumos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lumos/compliance/lumos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lumos-compliance.yml
created: '2026-03-16'
description: Lumos is the first Autonomous Identity Platform that helps organizations discover and manage access to all apps with enhanced security, increased productivity, and reduced cost. Lumos automates access requests, enforces least privilege, speeds up user access reviews, and eliminates extra SaaS app spending through 80+ connectors and an API.
finops:
- has_sources: true
  method: derived
  name: Lumos Finops
  primary_unit: ''
  service_category: ''
  slug: lumos-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lumos.png
layout: provider
mcp_servers:
- description: 'Lumos ships TWO first-party remote MCP servers on its own API host: an end-user server for self-service access requests, and an admin server whose tools are selected per-connection through a `toolsets'
  name: Lumos MCP
  slug: lumos-mcp
modified: '2026-08-29'
name: Lumos
nav: Providers
network: true
overview: 'Lumos publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Tasks API, Access Reviews API, Core API, and 7 more. Tagged areas include Identity and Access Management, Access Reviews, Deprovisioning, Identity Governance, and Identity Platform.


  The Lumos catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Lumos'' developer surface includes authentication, documentation, support, getting-started guide, engineering blog, signup flow, CLI, and 38 more developer resources.'
plans:
- name: Lumos Plans Pricing
  plan_count: 0
  slug: lumos-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Lumos Rate Limits
  slug: lumos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Lumos API Rules
  rule_count: 54
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 10
  slug: lumos-rules
scopes:
- name: Lumos Scopes
  scope_count: 14
  slug: lumos-scopes
  summary_line: 14 scopes · authorization_code
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.89
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 68.1
    developer_ergonomics: 73.8
    discoverability: 75.0
    operational_transparency: 59.5
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lumos/lumos-2026-06-20T184756.png
security:
- kind: authentication
  name: Lumos Authentication
  slug: lumos-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Lumos Domain Security
  slug: lumos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lumos Trust Center
  slug: lumos-trust-center
  summary_line: trust center published
skill_count: 4
skills:
- name: lumos-clear-task-queue
  slug: lumos-clear-task-queue
  url: https://artifacts.apis.io/lumos/skills/lumos-clear-task-queue.md
- name: lumos-offboard-user
  slug: lumos-offboard-user
  url: https://artifacts.apis.io/lumos/skills/lumos-offboard-user.md
- name: lumos-request-access
  slug: lumos-request-access
  url: https://artifacts.apis.io/lumos/skills/lumos-request-access.md
- name: lumos-run-access-review
  slug: lumos-run-access-review
  url: https://artifacts.apis.io/lumos/skills/lumos-run-access-review.md
slug: lumos
tags:
- Identity and Access Management
- Access Reviews
- Deprovisioning
- Identity Governance
- Identity Platform
- Least Privilege
- Provisioning
- SaaS Management
- Shadow IT
website: https://www.lumos.com/
---
