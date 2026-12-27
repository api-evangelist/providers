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
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Google Chat Agentic Access
  operation_count: 55
  slug: google-chat-agentic-access
  summary_line: 55 operations · 31 acting
api_count: 1
apis:
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Spaces API from Google Chat — 1 operation(s) for spaces.
  name: Google Chat Spaces API
  phrasing_intents:
  - id: listSpaces
    intent: List spaces I'm a member of
    question: Which Google Chat spaces am I a member of?
  - id: createSpace
    intent: Create a space
    question: How do I create a new Google Chat space?
  - id: chat.spaces.patch
    intent: Update a space's details
    question: How do I rename a space or change its settings?
  - id: chat.spaces.delete
    intent: Delete a space
    question: How do I delete a named space?
  - id: chat.spaces.get
    intent: Get a space's details
    question: What type and details does a particular space have?
  - id: chat.spaces.findGroupChats
    intent: Find group chats with specific users
    question: Is there already a group chat with me and a set of other people?
  - id: chat.spaces.completeImport
    intent: Complete a space import
    question: How do I make an imported space visible to users?
  - id: chat.spaces.search
    intent: Search a Workspace for spaces
    question: How do I search all spaces in my Google Workspace organization?
  phrasing_ops: 31
  slug: google-chat-spaces-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Chat Media API from Google Chat — 2 operation(s) for chat media.
  name: Google Chat Chat Media API
  phrasing_intents:
  - id: chat.media.download
    intent: Download a media attachment
    question: How do I download a media file from a Chat message?
  - id: chat.media.upload
    intent: Upload a media attachment
    question: How do I attach a file to a Chat message?
  phrasing_ops: 2
  slug: google-chat-media-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Chat Users API from Google Chat — 12 operation(s) for chat users.
  name: Google Chat Chat Users API
  phrasing_intents:
  - id: chat.users.spaces.updateSpaceReadState
    intent: Mark a user's space read state
    question: How do I mark a user's space as read?
  - id: chat.users.spaces.getSpaceReadState
    intent: Get a user's read state in a space
    question: How do I find out which messages a user has read in a space?
  - id: chat.users.spaces.spaceNotificationSetting.get
    intent: Get a user's space notification setting
    question: Is a user muted in a particular space?
  - id: chat.users.spaces.spaceNotificationSetting.patch
    intent: Mute or unmute a user in a space
    question: How do I mute a user so they stop getting notifications in a space?
  - id: chat.users.spaces.threads.getThreadReadState
    intent: Get a user's read state in a thread
    question: Have I read all the messages in a thread?
  - id: chat.users.sections.position
    intent: Reorder a user's sections
    question: How do I move a section above or below another section?
  - id: chat.users.sections.create
    intent: Create a custom section
    question: How do I create a new section to group my spaces?
  - id: chat.users.sections.list
    intent: List a user's sections
    question: What sections has a user created?
  phrasing_ops: 17
  slug: google-chat-users-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Google Chat API API from Google Chat, for google chat api.
  name: Google Chat Google Chat API
  slug: google-chat-google-chat-api-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Members API from Google Chat, for members.
  name: Google Chat Members API
  slug: google-chat-members-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Messages API from Google Chat, for messages.
  name: Google Chat Messages API
  slug: google-chat-messages-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Reactions API from Google Chat, for reactions.
  name: Google Chat Reactions API
  slug: google-chat-reactions-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Spaces:setup API from Google Chat, for spaces:setup.
  name: Google Chat Spaces:setup API
  slug: google-chat-spaces-setup-api
- baseURL: https://chat.googleapis.com
  baseurl_source: declared
  description: The Custom Emojis API from Google Chat, for custom emojis.
  name: Google Chat Custom Emojis API
  phrasing_intents:
  - id: chat.customEmojis.create
    intent: Create a custom emoji
    question: How do I add a custom emoji to Google Chat?
  - id: chat.customEmojis.list
    intent: List custom emojis
    question: Which custom emojis have I uploaded to Google Chat?
  - id: chat.customEmojis.delete
    intent: Delete a custom emoji
    question: How do I remove a custom emoji I uploaded?
  - id: chat.customEmojis.get
    intent: Get a custom emoji
    question: How do I look up the details of one custom emoji?
  phrasing_ops: 4
  slug: google-chat-custom-emojis-api
artifact_total: 43
collections:
- collection_type: postman
  name: Google Chat customEmojis API
  slug: postman-google-chat-customemojis-api
- collection_type: postman
  name: Google Chat customEmojis Google Chat API API
  slug: postman-google-chat-google-chat-api-api
- collection_type: postman
  name: Google Chat customEmojis Members API
  slug: postman-google-chat-members-api
- collection_type: postman
  name: Google Chat customEmojis Messages API
  slug: postman-google-chat-messages-api
- collection_type: postman
  name: Google Chat customEmojis Reactions API
  slug: postman-google-chat-reactions-api
- collection_type: postman
  name: Google Chat customEmojis Spaces API
  slug: postman-google-chat-spaces-api
- collection_type: postman
  name: Google Chat customEmojis Spaces:setup API
  slug: postman-google-chat-spaces-setup-api
- collection_type: open
  name: Google Chat customEmojis API
  slug: open-google-chat-customemojis-api
- collection_type: open
  name: Google Chat customEmojis Google Chat API API
  slug: open-google-chat-google-chat-api-api
- collection_type: open
  name: Google Chat customEmojis Members API
  slug: open-google-chat-members-api
- collection_type: open
  name: Google Chat customEmojis Messages API
  slug: open-google-chat-messages-api
- collection_type: open
  name: Google Chat customEmojis Reactions API
  slug: open-google-chat-reactions-api
- collection_type: open
  name: Google Chat customEmojis Spaces API
  slug: open-google-chat-spaces-api
- collection_type: open
  name: Google Chat customEmojis Spaces:setup API
  slug: open-google-chat-spaces-setup-api
- collection_type: open
  name: Google Chat API
  slug: open-openapi
common:
- group: agent
  href: https://artifacts.apis.io/google-chat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/google-chat/well-known/google-chat-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-chat-www-security.txt
- group: design
  href: https://artifacts.apis.io/google-chat/rules/google-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/google-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/google-chat/rules/google-chat-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-chat-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-chat/json-ld/google-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-chat/vocabulary/google-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-chat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-chat/data-model/google-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-chat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/google-chat/changelog/google-chat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/google-chat-changelog.yml
- group: design
  href: https://artifacts.apis.io/google-chat/conventions/google-chat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/google-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-chat/conventions/google-chat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-chat/lifecycle/google-chat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-chat-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-chat/errors/google-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-chat/conformance/google-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-chat-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-chat/overlays/google-chat-custom-emojis-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-chat-custom-emojis-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-chat/llms/google-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-chat-llms.txt
- group: build
  href: https://artifacts.apis.io/google-chat/mcp/google-chat-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/google-chat-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/google-chat/mcp/google-chat-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/google-chat-mcp.yml
- group: auth
  href: https://artifacts.apis.io/google-chat/well-known/google-chat-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-chat-security.txt
- group: agent
  href: https://artifacts.apis.io/google-chat/well-known/google-chat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-chat-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-chat/hosts/google-chat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/google-chat-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-chat/integrations/google-chat-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/google-chat-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-chat/packages/google-chat-packages.yml
  title: ''
  type: SDKs
  url: packages/google-chat-packages.yml
- group: build
  href: https://artifacts.apis.io/google-chat/packages/google-chat-packages.yml
  title: ''
  type: Packages
  url: packages/google-chat-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794455788222018
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: auth
  href: https://artifacts.apis.io/google-chat/authentication/google-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-chat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-chat/scopes/google-chat-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-chat-scopes.yml
- group: other
  href: https://artifacts.apis.io/google-chat/capabilities/google-chat-capability-edges.yml
  title: Google Chat Business Capability Map
  type: X-CapabilityMap
  url: capabilities/google-chat-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/google-chat/plans/google-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-chat-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-chat/rate-limits/google-chat-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-chat-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-chat/finops/google-chat-finops.yml
  title: ''
  type: FinOps
  url: finops/google-chat-finops.yml
- group: company
  title: ''
  type: Website
  url: https://workspace.google.com/products/chat/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-chat/overview
- group: agent
  href: https://artifacts.apis.io/google-chat/agentic-access/google-chat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-chat-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-chat/security/google-chat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-chat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-chat/security/google-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-chat-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/workspace/chat
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/chat/api/guides
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/identity/protocols/oauth2
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.google.com/appsstatus/dashboard/
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/workspace/chat/support
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/
- group: design
  href: https://artifacts.apis.io/google-chat/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-chat/terms/google-chat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-chat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-chat/eligibility/google-chat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-chat-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/google-chat/data-license/google-chat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-chat-data-license.yml
created: '2026-03-13'
description: The Google Chat API enables building Chat apps that integrate with Google Chat. It provides RESTful access to manage Chat spaces, memberships, messages, reactions, attachments, and custom emojis. The API supports creating conversational bots, automating messaging workflows, and managing organizational chat resources programmatically.
finops:
- has_sources: true
  method: derived
  name: Google Chat Finops
  primary_unit: user
  service_category: ''
  slug: google-chat-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-chat.png
jsonld:
- class_count: 120
  name: Google Chat Context
  property_count: 242
  slug: google-chat-context
- class_count: 4
  name: Json Ld Context
  property_count: 4
  slug: json-ld
layout: provider
mcp_servers:
- description: Remote MCP server at chatmcp.googleapis.com requiring OAuth; 9 tools listed.
  name: Google Chat MCP server
  slug: google-chat-mcp-server
modified: '2026-09-16'
name: Google Chat
nav: Providers
network: true
overview: 'Google Chat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Spaces API, Chat Media API, Chat Users API, and 6 more. Tagged areas include Chat, Collaboration, Google, Google Workspace, and Messaging.


  The Google Chat catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Chat''s developer surface includes changelog, sandbox, documentation, authentication, developer portal, getting-started guide, pricing, and 45 more developer resources.'
plans:
- name: Google Chat Plans Pricing
  plan_count: 4
  slug: google-chat-plans-pricing
- name: Google Chat Price Estimates
  plan_count: 0
  slug: google-chat-price-estimates
random_paper: 18
rate_limits:
- limit_count: 13
  name: Google Chat Rate Limits
  slug: google-chat-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Chat — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-chat-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Chat API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 12
  slug: google-chat-rules
scopes:
- name: Google Chat Scopes
  scope_count: 41
  slug: google-chat-scopes
  summary_line: 41 scopes · authorizationCode
score:
  band: exemplar
  composite: 71.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 67.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.11
  coverage:
    artifact_dirs: 45
    catalog_earned: 86.2
    catalog_earned_first_party: 24.0
    catalog_gap: 28.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.6
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 76.0
    developer_ergonomics: 65.7
    discoverability: 85.0
    operational_transparency: 71.4
  previous_composite: 71.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 44.4
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-chat/google-chat-2026-06-20T182033.png
security:
- kind: authentication
  name: Google Chat Authentication
  slug: google-chat-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Chat Domain Security
  slug: google-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Chat Vulnerability Disclosure
  slug: google-chat-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: google-chat-add-member
  slug: google-chat-add-member
  url: https://artifacts.apis.io/google-chat/skills/google-chat-add-member.md
- name: google-chat-create-space-and-post-message
  slug: google-chat-create-space-and-post-message
  url: https://artifacts.apis.io/google-chat/skills/google-chat-create-space-and-post-message.md
- name: google-chat-media-upload-download
  slug: google-chat-media-upload-download
  url: https://artifacts.apis.io/google-chat/skills/google-chat-media-upload-download.md
- name: google-chat-messages-list-and-create
  slug: google-chat-messages-list-and-create
  url: https://artifacts.apis.io/google-chat/skills/google-chat-messages-list-and-create.md
- name: google-chat-set-user-away
  slug: google-chat-set-user-away
  url: https://artifacts.apis.io/google-chat/skills/google-chat-set-user-away.md
slug: google-chat
tags:
- Chat
- Collaboration
- Google
- Google Workspace
- Messaging
- Spaces
website: https://workspace.google.com/products/chat/
---
