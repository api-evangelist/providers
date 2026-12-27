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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: partial
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 54.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 52
  human_in_the_loop: 3
  name: rendobar-com Agentic Access
  operation_count: 104
  slug: rendobar-com-agentic-access
  summary_line: 104 operations · 52 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Plan limits and enabled features for the authenticated account
  name: rendobar-com Account API
  phrasing_intents:
  - id: getAccountCapabilities
    intent: Check my account's plan limits and features
    question: What plan limits and features does my account have?
  phrasing_ops: 1
  slug: rendobar-com-account-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Create and manage API keys
  name: rendobar-com API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my organization's API keys
    question: Which API keys exist in my organization?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my organization?
  - id: revokeApiKey
    intent: Revoke an API key
    question: How do I permanently disable an API key?
  - id: updateApiKey
    intent: Rename or enable/disable an API key
    question: Can I rename an existing API key?
  phrasing_ops: 4
  slug: rendobar-com-api-keys-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Upload and manage PSD templates and design assets
  name: rendobar-com Assets API
  phrasing_intents:
  - id: createAsset
    intent: Start an asset upload
    question: How do I upload a video so I can process it later?
  - id: listAssets
    intent: List my organization's assets
    question: Which videos and images has my organization uploaded?
  - id: listAssetTemplates
    intent: List PSD templates
    question: What Photoshop templates are available for my assets?
  - id: getAsset
    intent: Get an asset's details
    question: What is the status and lifecycle of a particular asset?
  - id: deleteAsset
    intent: Delete an asset
    question: Can I delete an asset I no longer need?
  - id: completeAssetUpload
    intent: Finalize an asset upload
    question: How do I mark an uploaded file as ready?
  - id: downloadAsset
    intent: Get a download URL for an asset
    question: How do I get a link to download a ready asset?
  - id: getAssetContent
    intent: Download an asset's content
    question: Can I fetch the raw content of an asset directly?
  phrasing_ops: 9
  slug: rendobar-com-assets-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Check account balance and usage history
  name: rendobar-com Billing API
  phrasing_intents:
  - id: getBillingState
    intent: Get my billing state
    question: How much credit do I have left and what plan am I on?
  - id: getUsageByClient
    intent: Break down usage by client
    question: Which client, SDK or integration submitted the most jobs?
  - id: listTransactions
    intent: List credit transaction history
    question: What credit transactions have happened on my account?
  - id: getUsage
    intent: Get usage in dollar amounts
    question: How much have I used in credits this month?
  - id: cancelCreditSchedule
    intent: Stop a recurring credit top-up
    question: How do I stop my monthly credit top-up?
  - id: createCreditsCheckout
    intent: Buy more credits
    question: How do I buy more credits?
  - id: createPlanCheckout
    intent: Subscribe to a paid plan
    question: How do I upgrade to the Pro or Studio plan?
  - id: createProCheckout
    intent: Subscribe to the Pro plan (deprecated)
    question: Is there an older endpoint for the Pro plan?
  phrasing_ops: 16
  slug: rendobar-com-billing-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: 'Helpers for the compose job that render nothing: the effects reference, and validating params before submitting'
  name: rendobar-com Compose API
  phrasing_intents:
  - id: validateCompose
    intent: Preview a video compose job cost and validity
    question: How much will a video compose job cost before I render it?
  - id: listComposeEffects
    intent: List built-in compose effects
    question: What built-in effects can I apply to a video in a compose job?
  - id: listComposeEngineEffects
    intent: List engine filters
    question: Which filters can I apply with an engine effect?
  phrasing_ops: 3
  slug: rendobar-com-compose-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  conformant_ops: 1
  description: Job creation and management (submit, list, get, cancel, download)
  name: rendobar-com Jobs API
  phrasing_intents:
  - id: listJobTypes
    intent: List media processing job types
    question: What kinds of media jobs can I submit, like watermarking or transcoding?
  - id: getJobTypeSchema
    intent: Get the input schema for a job type
    question: What inputs does a watermark or transcode job need?
  - id: submitJob
    intent: Submit a media processing job
    question: How do I transcode a video or add a watermark?
  - id: listJobs
    intent: List submitted media jobs
    question: Which media jobs has my organization submitted?
  - id: getJobStats
    intent: Get media job statistics
    question: How many media jobs has my organization run this week?
  - id: getJob
    intent: Get a media job's details
    question: What are the details of one media job?
  - id: retryDeliveries
    intent: Retry failed storage deliveries
    question: How do I resend a job's output to storage when deliveries failed?
  - id: cancelJob
    intent: Cancel a waiting or dispatched job
    question: Can I cancel a job that is still waiting or dispatched?
  phrasing_ops: 18
  slug: rendobar-com-jobs-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Generation model catalog (image.generate / image.edit)
  name: rendobar-com Models API
  phrasing_intents:
  - id: listModels
    intent: List image generation models
    question: Which image generation models are available and how much do they cost?
  phrasing_ops: 1
  slug: rendobar-com-models-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Messages for the organization and each member's read state
  name: rendobar-com Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List my organization's notifications
    question: Which notifications have I not read yet?
  - id: markNotificationsRead
    intent: Mark notifications read
    question: How do I mark several notifications as read at once?
  phrasing_ops: 2
  slug: rendobar-com-notifications-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Manage organizations and their settings
  name: rendobar-com Organizations API
  phrasing_intents:
  - id: listOrgs
    intent: List organizations I belong to
    question: Which organizations am I a member of?
  - id: createOrg
    intent: Create an organization
    question: How do I create a new organization?
  - id: getCurrentOrg
    intent: Get my current organization
    question: What is my current organization's name and plan?
  - id: updateOrg
    intent: Rename or relabel my organization
    question: Can I change the name or slug of my organization?
  - id: deleteOrg
    intent: Delete my organization
    question: How do I permanently delete my organization?
  - id: sendExitFeedback
    intent: Tell why I'm deleting my organization
    question: Can I give feedback before deleting my organization?
  - id: getOrgSettings
    intent: Get my organization's settings
    question: Which region is my organization pinned to?
  - id: updateOrgSettings
    intent: Change my organization's settings
    question: Can I pin my organization to a region?
  phrasing_ops: 15
  slug: rendobar-com-organizations-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Create and manage public share links for job outputs
  name: rendobar-com Sharing API
  phrasing_intents:
  - id: createJobShare
    intent: Create a public share link for a job
    question: How do I make a job's output publicly shareable?
  - id: deleteJobShare
    intent: Remove a job's public share link
    question: How do I take a job's output off the public CDN?
  - id: getJobShare
    intent: Get a job's share link
    question: Where is the public URL for a job's output?
  phrasing_ops: 3
  slug: rendobar-com-sharing-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Connect your own buckets, then read from them and deliver to them by id
  name: rendobar-com Storage API
  phrasing_intents:
  - id: createStorage
    intent: Connect a storage bucket
    question: How do I connect my own S3 bucket to Rendobar?
  - id: listStorage
    intent: List connected storage connections
    question: Which storage buckets are connected to my account?
  - id: lookUpS3Bucket
    intent: Check whether an S3 bucket name is taken
    question: Is a given S3 bucket name already taken?
  - id: listAccountBuckets
    intent: List buckets visible through a storage connection
    question: Which buckets can my connected storage account see?
  - id: prepareAwsStorage
    intent: Start connecting an S3 bucket with a CloudFormation link
    question: Can I connect an S3 bucket without exposing access keys?
  - id: startSupabaseStorage
    intent: Start signing in to Supabase for a storage connection
    question: How do I connect a Supabase project as a storage connection?
  - id: getSupabaseSession
    intent: List projects a Supabase sign-in can see
    question: Which Supabase projects can my sign-in reach?
  - id: listSupabaseBuckets
    intent: List buckets in a Supabase project
    question: Which buckets does a particular Supabase project have?
  phrasing_ops: 15
  slug: rendobar-com-storage-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Invite, promote and remove organization members
  name: rendobar-com Team API
  phrasing_intents:
  - id: inviteTeamMember
    intent: Invite a team member to the organization
    question: How do I invite a colleague to join our organization?
  - id: updateTeamMemberRole
    intent: Change a team member's role
    question: How do I make someone an admin in our organization?
  - id: removeTeamMember
    intent: Remove a team member from the organization
    question: How do I remove someone from our organization?
  - id: revokeTeamInvitation
    intent: Revoke a pending team invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  phrasing_ops: 4
  slug: rendobar-com-team-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Tokenized upload sessions for clients without filesystem access
  name: rendobar-com Upload Sessions API
  phrasing_intents:
  - id: getUploadSession
    intent: Check an upload session's status
    question: Has my upload session finished yet?
  - id: addUploadSessionFile
    intent: Start uploading a file to a session
    question: How do I upload a video to an upload session?
  - id: completeUploadSessionFile
    intent: Finish uploading a file to a session
    question: How do I confirm a file upload to a session actually landed?
  - id: completeUploadSession
    intent: Mark an upload session done
    question: How do I tell the system an upload session is finished?
  phrasing_ops: 4
  slug: rendobar-com-upload-sessions-api
- baseURL: https://api.rendobar.com
  baseurl_source: declared
  description: Configure webhook endpoints and view delivery history
  name: rendobar-com Webhooks API
  phrasing_intents:
  - id: createWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I receive webhook notifications when jobs finish?
  - id: listWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints does my organization have set up?
  - id: getWebhookEndpoint
    intent: Get a webhook endpoint
    question: What events does a specific webhook endpoint subscribe to?
  - id: updateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I permanently remove a webhook endpoint?
  - id: rotateWebhookSecret
    intent: Rotate a webhook endpoint's signing secret
    question: How do I rotate the signing secret of a webhook endpoint?
  - id: testWebhookEndpoint
    intent: Send a test webhook event
    question: Can I test a webhook endpoint without enabling it?
  - id: listWebhookDeliveries
    intent: List webhook deliveries
    question: Which webhook deliveries failed for a particular job?
  phrasing_ops: 9
  slug: rendobar-com-webhooks-api
artifact_total: 28
common:
- group: other
  href: https://artifacts.apis.io/rendobar-com/capabilities/rendobar-com-capability-edges.yml
  title: rendobar-com Business Capability Map
  type: CapabilityMap
  url: capabilities/rendobar-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rendobar-com/agentic-access/rendobar-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rendobar-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/rendobar-com/rate-limits/rendobar-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rendobar-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rendobar-com/plans/rendobar-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rendobar-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rendobar-com/rules/rendobar-com-rules.yml
  title: ''
  type: Spectral
  url: rules/rendobar-com-rules.yml
- group: design
  href: https://artifacts.apis.io/rendobar-com/json-ld/rendobar-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rendobar-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/rendobar-com/vocabulary/rendobar-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rendobar-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/rendobar-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rendobar-com/data-model/rendobar-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rendobar-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/rendobar-com/cli/rendobar-com-cli.yml
  title: ''
  type: CLI
  url: cli/rendobar-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/rendobar-com/authentication/rendobar-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rendobar-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rendobar-com/scopes/rendobar-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rendobar-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/rendobar-com/errors/rendobar-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rendobar-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rendobar-com/conformance/rendobar-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rendobar-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rendobar-com/llms/rendobar-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rendobar-com-llms.txt
- group: build
  href: https://artifacts.apis.io/rendobar-com/mcp/rendobar-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/rendobar-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/rendobar-com/mcp/rendobar-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rendobar-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rendobar-com/well-known/rendobar-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rendobar-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rendobar-com/hosts/rendobar-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rendobar-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rendobar-com/vendors/rendobar-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rendobar-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/rendobar-com/packages/rendobar-com-packages.yml
  title: ''
  type: SDKs
  url: packages/rendobar-com-packages.yml
- group: build
  href: https://artifacts.apis.io/rendobar-com/packages/rendobar-com-packages.yml
  title: ''
  type: Packages
  url: packages/rendobar-com-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://rendobar.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/rendobar-com/security/rendobar-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rendobar-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rendobar.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.rendobar.com
- group: docs
  title: ''
  type: Documentation
  url: https://rendobar.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.rendobar.com
- group: commercial
  title: ''
  type: Pricing
  url: https://rendobar.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://rendobar.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://rendobar.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rendobar
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/rendobar/agent-skills
created: '2026-10-31'
description: Rendobar provides a serverless media processing and AI generation API that lets developers generate images, transcode and compose video, add burned‑in captions, watermark, compress, and apply AI‑driven transformations using a single FFmpeg‑based endpoint. It offers credit‑based billing with a free $5 signup credit, no credit‑card required, and supports MCP‑native integration for tool calling. The platform serves worldwide customers and emphasizes privacy‑friendly video redaction and QR‑code generation.
finops:
- has_sources: true
  method: derived
  name: rendobar-com Finops
  primary_unit: ''
  service_category: ''
  slug: rendobar-com-finops
  template: true
image: https://rendobar.com/brand/og-default.jpg
json_schemas:
- name: ConnectorField
  property_count: 16
  slug: rendobar-com-connector-field
- name: ConnectorInput
  property_count: 18
  slug: rendobar-com-connector-input
- name: GenModel
  property_count: 10
  slug: rendobar-com-gen-model
jsonld:
- class_count: 2
  name: Rendobar Com Context
  property_count: 27
  slug: rendobar-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.rendobar.com.
  name: rendobar-com MCP Server
  slug: rendobar-com-mcp-yml
modified: '2026-10-31'
name: rendobar-com
nav: Providers
network: true
overview: 'rendobar-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, API Keys API, Assets API, and 11 more. Tagged areas include Company, Video Processing, FFmpeg, Artificial Intelligence, and Serverless.


  The rendobar-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  rendobar-com''s developer surface includes CLI, authentication, getting-started guide, documentation, API reference, pricing, engineering blog, and 26 more developer resources.'
plans:
- name: rendobar-com Plans Pricing
  plan_count: 3
  slug: rendobar-com-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: rendobar-com Rate Limits
  slug: rendobar-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: rendobar-com API Rules
  rule_count: 17
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 4
  slug: rendobar-com-rules
scopes:
- name: rendobar-com Scopes
  scope_count: 14
  slug: rendobar-com-scopes
  summary_line: 14 scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.91
      facet: regulatory
      mean: 15.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 54.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.15
  coverage:
    artifact_dirs: 40
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 72.1
    developer_ergonomics: 65.6
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/rendobar-com/rendobar-com-2026-11-03T142145.png
security:
- kind: authentication
  name: rendobar-com Authentication
  slug: rendobar-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: rendobar-com Domain Security
  slug: rendobar-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: rendobar-com-mcp-tools
  slug: rendobar-com-mcp-tools
  url: https://artifacts.apis.io/rendobar-com/skills/rendobar-com-mcp-tools.md
slug: rendobar-com
tags:
- Company
- Video Processing
- FFmpeg
- Artificial Intelligence
- Serverless
- Media API
website: https://rendobar.com/
---
