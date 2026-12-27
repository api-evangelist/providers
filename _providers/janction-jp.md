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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 2
  name: janction-jp Agentic Access
  operation_count: 80
  slug: janction-jp-agentic-access
  summary_line: 80 operations · 44 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Assets API from janction-jp — 1 operation(s) for assets.
  name: janction-jp Assets API
  phrasing_intents:
  - id: assets_search_v1_assets_search_get
    intent: Search Poly Haven's CC0 assets
    question: Can I find free 3D models or textures on Poly Haven?
  phrasing_ops: 1
  slug: janction-jp-assets-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Batches API from janction-jp — 3 operation(s) for batches.
  name: janction-jp Batches API
  phrasing_intents:
  - id: create_batch_v1_batches_post
    intent: Submit a batch of renders
    question: How do I render a whole product catalog in one batch?
  - id: list_batches_v1_batches_get
    intent: List my render batches
    question: Which render batches have I submitted recently?
  - id: get_batch_v1_batches__batch_id__get
    intent: Check a render batch's status
    question: Did every item in my render batch finish?
  - id: retry_batch_v1_batches__batch_id__retry_post
    intent: Retry failed items in a batch
    question: How do I re-render only the items that failed in a batch?
  phrasing_ops: 4
  slug: janction-jp-batches-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Billing API from janction-jp — 13 operation(s) for billing.
  name: janction-jp Billing API
  phrasing_intents:
  - id: billing_card_v1_billing_card_post
    intent: Add a payment card
    question: How do I add a credit card to my JANCTION account?
  - id: billing_checkout_v1_billing_checkout_post
    intent: Pay a billing amount
    question: How do I pay a specific yen amount to my account?
  - id: billing_x402_topup_v1_billing_x402_topup_post
    intent: Top up with a payment card
    question: How do I top up my account using a payment card?
  - id: billing_sync_v1_billing_sync_post
    intent: Sync billing with a payment card
    question: How do I sync my billing with a payment card?
  - id: billing_success_v1_billing_success_get
    intent: Check a billing checkout session
    question: Did my billing checkout session succeed?
  - id: billing_cancel_v1_billing_cancel_get
    intent: Check a billing checkout cancellation
    question: Did my billing checkout get cancelled?
  - id: billing_webhook_v1_billing_webhook_post
    intent: Receive billing webhook events
    question: How do I receive billing events like payments and subscriptions?
  - id: get_autocharge_v1_billing_autocharge_get
    intent: Get auto-charge settings
    question: Is auto-charge on for my account?
  phrasing_ops: 14
  slug: janction-jp-billing-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Capabilities API from janction-jp — 1 operation(s) for capabilities.
  name: janction-jp Capabilities API
  phrasing_intents:
  - id: v1_capabilities_v1_capabilities_get
    intent: List the render capabilities
    question: What GPU and Blender versions does the render farm support?
  phrasing_ops: 1
  slug: janction-jp-capabilities-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Connections API from janction-jp — 2 operation(s) for connections.
  name: janction-jp Connections API
  phrasing_intents:
  - id: list_connections_v1_connections_get
    intent: List apps connected to my key
    question: Which AI apps have connected to my JANCTION key?
  - id: disconnect_v1_connections__conn_id__delete
    intent: Disconnect an app from my key
    question: How do I revoke one app's token without losing my key?
  phrasing_ops: 2
  slug: janction-jp-connections-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Drops API from janction-jp — 1 operation(s) for drops.
  name: janction-jp Drops API
  phrasing_intents:
  - id: create_drop_v1_drops_post
    intent: Create a render drop
    question: How do I create a render drop from a file?
  phrasing_ops: 1
  slug: janction-jp-drops-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Email API from janction-jp — 2 operation(s) for email.
  name: janction-jp Email API
  phrasing_intents:
  - id: email_confirm_page_v1_email_confirm_get
    intent: Open the email confirmation page
    question: How do I confirm my email address from a link in a newsletter?
  - id: email_confirm_v1_email_confirm_post
    intent: Confirm an email address
    question: How do I confirm my email address after clicking a link?
  - id: email_unsubscribe_page_v1_email_unsubscribe_get
    intent: Open the email unsubscribe page
    question: How do I unsubscribe from a newsletter by email link?
  - id: email_unsubscribe_v1_email_unsubscribe_post
    intent: Unsubscribe from a newsletter
    question: How do I unsubscribe from a newsletter I no longer want?
  phrasing_ops: 4
  slug: janction-jp-email-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Estimate API from janction-jp — 1 operation(s) for estimate.
  name: janction-jp Estimate API
  phrasing_intents:
  - id: estimate_job_v1_estimate_post
    intent: Estimate GPU seconds for a render job
    question: How many GPU seconds will my Blender scene take to render?
  phrasing_ops: 1
  slug: janction-jp-estimate-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Files API from janction-jp — 7 operation(s) for files.
  name: janction-jp Files API
  phrasing_intents:
  - id: upload_file_v1_files_post
    intent: Upload a Blender scene or script
    question: How do I upload a .blend file to render on JANCTION?
  - id: lookup_file_v1_files_lookup_get
    intent: Check whether a file was uploaded before
    question: Has this exact scene already been uploaded to JANCTION?
  - id: get_file_v1_files__file_id__get
    intent: Get details of an uploaded scene
    question: What are the details of a scene I uploaded?
  - id: upload_file_from_url_v1_files_url_post
    intent: Upload a scene from a URL
    question: Can I upload a scene file by pasting its HTTPS link?
  - id: upload_assets_v1_files__file_id__assets_post
    intent: Add textures and companion files to a scene
    question: How do I add textures a scene references?
  - id: scene_manifest_v1_files__file_id__manifest_post
    intent: Generate a scene manifest
    question: Can I generate a manifest listing what a scene references?
  - id: add_assets_urls_v1_files__file_id__assets_urls_post
    intent: Add assets by URL or Poly Haven ID
    question: Can I add Poly Haven assets to a scene by their ID?
  phrasing_ops: 7
  slug: janction-jp-files-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Health API from janction-jp — 1 operation(s) for health.
  name: janction-jp Health API
  phrasing_intents:
  - id: health_v1_health_get
    intent: Check the render farm's health
    question: Is the render farm up and how many workers are online?
  phrasing_ops: 1
  slug: janction-jp-health-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The JANCTION Render API API from janction-jp — 1 operation(s) for janction render api.
  name: janction-jp JANCTION Render API
  phrasing_intents:
  - id: api_root_v1__get
    intent: Get the render API root
    question: What does the render API's root return?
  phrasing_ops: 1
  slug: janction-jp-janction-render-api-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Jobs API from janction-jp — 10 operation(s) for jobs.
  name: janction-jp Jobs API
  phrasing_intents:
  - id: share_job_v1_jobs__job_id__share_post
    intent: Share a finished render as a public page
    question: How do I publish a finished render so others can view it?
  - id: unshare_job_v1_jobs__job_id__share_delete
    intent: Remove a render's public page
    question: How do I take down the public page of a finished render?
  - id: job_feedback_v1_jobs__job_id__feedback_post
    intent: Leave feedback on a render job
    question: How do I leave feedback on a finished render job?
  - id: job_feedback_get_v1_jobs__job_id__feedback_get
    intent: Get feedback for a render job
    question: What feedback was left on a finished render job?
  - id: submit_job_v1_jobs_post
    intent: Submit a render job
    question: How do I render a Blender scene on JANCTION's GPU farm?
  - id: list_jobs_v1_jobs_get
    intent: List recent render jobs
    question: Which render jobs have I submitted recently?
  - id: get_job_v1_jobs__job_id__get
    intent: Check a render job's status
    question: Has my render job finished yet?
  - id: cancel_job_v1_jobs__job_id__delete
    intent: Cancel a render job (DELETE)
    question: How do I cancel a render job with the DELETE method?
  phrasing_ops: 14
  slug: janction-jp-jobs-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Keys API from janction-jp — 2 operation(s) for keys.
  name: janction-jp Keys API
  phrasing_intents:
  - id: create_key_v1_keys_post
    intent: Create an API key for the render farm
    question: How do I get an API key to render Blender files on JANCTION?
  - id: revoke_own_key_v1_keys_revoke_post
    intent: Revoke a leaked render key
    question: What happens to every app using a render key if I revoke it?
  phrasing_ops: 2
  slug: janction-jp-keys-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Ledger API from janction-jp — 1 operation(s) for ledger.
  name: janction-jp Ledger API
  phrasing_intents:
  - id: ledger_v1_ledger_get
    intent: View my render credit ledger
    question: How much render credit have I used so far?
  phrasing_ops: 1
  slug: janction-jp-ledger-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Me API from janction-jp — 6 operation(s) for me.
  name: janction-jp Me API
  phrasing_intents:
  - id: erase_my_data_v1_me_data_delete
    intent: Erase my inputs and results now
    question: How do I wipe every scene, render and share page of my key immediately?
  - id: me_v1_me_get
    intent: Check my usage and credit
    question: How much free GPU time do I have left today?
  - id: set_my_limits_v1_me_limits_post
    intent: Set my daily or per-job GPU limits
    question: Can I cap how much I spend per job or per day?
  - id: set_my_email_v1_me_email_post
    intent: Set my email address
    question: How do I add an email to my account?
  - id: delete_my_email_v1_me_email_delete
    intent: Remove my email address
    question: How do I remove the email from my account?
  - id: my_grants_v1_me_storage_grants_get
    intent: List my storage grants
    question: Which storage grants do I have?
  - id: my_grant_revoke_v1_me_storage_grants__grant_id__revoke_post
    intent: Revoke a storage grant
    question: How do I revoke a storage grant I no longer need?
  phrasing_ops: 7
  slug: janction-jp-me-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Outcomes API from janction-jp — 2 operation(s) for outcomes.
  name: janction-jp Outcomes API
  phrasing_intents:
  - id: outcomes_catalog_v1_outcomes_get
    intent: List render outcomes
    question: Which render outcomes have I submitted?
  - id: submit_outcome_v1_outcomes__name__post
    intent: Submit a render outcome
    question: How do I report a render result back to the agent?
  phrasing_ops: 2
  slug: janction-jp-outcomes-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Pricing API from janction-jp — 1 operation(s) for pricing.
  name: janction-jp Pricing API
  phrasing_intents:
  - id: public_pricing_v1_pricing_get
    intent: Get public render pricing
    question: How much does it cost to render frames on JANCTION?
  phrasing_ops: 1
  slug: janction-jp-pricing-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Scenes API from janction-jp — 1 operation(s) for scenes.
  name: janction-jp Scenes API
  phrasing_intents:
  - id: scene_preflight_v1_scenes__scene_id__preflight_post
    intent: Check a scene for rendering issues
    question: Does this scene have any issues that would stop it rendering?
  phrasing_ops: 1
  slug: janction-jp-scenes-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Shares API from janction-jp — 2 operation(s) for shares.
  name: janction-jp Shares API
  phrasing_intents:
  - id: my_shares_v1_shares_get
    intent: List my share pages
    question: Which share pages have I published?
  - id: share_script_v1_shares__share_id__script_get
    intent: Get a share page's script
    question: What script does a share page use?
  phrasing_ops: 2
  slug: janction-jp-shares-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Start API from janction-jp — 1 operation(s) for start.
  name: janction-jp Start API
  phrasing_intents:
  - id: start_aifix_v1_start_aifix_post
    intent: Start an Aifix job
    question: How do I kick off a job that uses Aifix?
  phrasing_ops: 1
  slug: janction-jp-start-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Stats API from janction-jp — 1 operation(s) for stats.
  name: janction-jp Stats API
  phrasing_intents:
  - id: public_stats_v1_stats_get
    intent: Get public render farm stats
    question: How many render jobs are running on JANCTION right now?
  phrasing_ops: 1
  slug: janction-jp-stats-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Tasks API from janction-jp — 2 operation(s) for tasks.
  name: janction-jp Tasks API
  phrasing_intents:
  - id: submit_task_v1_tasks_post
    intent: Submit a render task
    question: How do I submit a Blender file for rendering on JANCTION?
  - id: get_task_v1_tasks__task_id__get
    intent: Get a render task's status
    question: Has my render job finished yet?
  phrasing_ops: 2
  slug: janction-jp-tasks-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Try API from janction-jp — 1 operation(s) for try.
  name: janction-jp Try API
  phrasing_intents:
  - id: try_preview_v1_try_post
    intent: Render a free preview without an API key
    question: Can I render a quick preview of a Blender scene without signing up first?
  phrasing_ops: 1
  slug: janction-jp-try-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  description: The Ui API from janction-jp — 1 operation(s) for ui.
  name: janction-jp UI API
  phrasing_intents:
  - id: ui_event_v1_ui_events_post
    intent: Send a UI event
    question: How do I send a UI event from a render job?
  phrasing_ops: 1
  slug: janction-jp-ui-api
- baseURL: https://render.janction.jp
  baseurl_source: declared
  conformant_ops: 0
  description: The Uploads API from janction-jp — 3 operation(s) for uploads.
  name: janction-jp Uploads API
  phrasing_intents:
  - id: upload_options_v1_uploads_options
    intent: Check upload options for a file
    question: What upload options does the file upload endpoint support?
  - id: create_upload_v1_uploads_post
    intent: Start a resumable upload of a .blend or 3D file
    question: How do I upload a large .blend file in parts?
  - id: upload_limits_v1_uploads_limits_get
    intent: Check how big a file my key can upload
    question: What is the maximum file size my API key can upload?
  - id: head_upload_v1_uploads__upload_id__head
    intent: Find where an upload stopped
    question: Where did my interrupted upload leave off?
  - id: get_upload_v1_uploads__upload_id__get
    intent: Check an upload's status
    question: Has my uploaded file finished checking?
  - id: delete_upload_v1_uploads__upload_id__delete
    intent: Cancel an unfinished upload
    question: How do I cancel an upload I no longer need?
  - id: patch_upload_v1_uploads__upload_id__patch
    intent: Send the next part of an upload
    question: How do I append the next chunk of a large file upload?
  phrasing_ops: 7
  slug: janction-jp-uploads-api
artifact_total: 38
common:
- group: other
  href: https://artifacts.apis.io/janction-jp/capabilities/janction-jp-capability-edges.yml
  title: janction-jp Business Capability Map
  type: CapabilityMap
  url: capabilities/janction-jp-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/janction-jp/agentic-access/janction-jp-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/janction-jp-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/janction-jp/rate-limits/janction-jp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/janction-jp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/janction-jp/plans/janction-jp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/janction-jp-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/janction-jp/rules/janction-jp-rules.yml
  title: ''
  type: Spectral
  url: rules/janction-jp-rules.yml
- group: design
  href: https://artifacts.apis.io/janction-jp/json-ld/janction-jp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/janction-jp-context.jsonld
- group: design
  href: https://artifacts.apis.io/janction-jp/vocabulary/janction-jp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/janction-jp-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/janction-jp/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/janction-jp/data-model/janction-jp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/janction-jp-data-model.yml
- group: operate
  href: https://artifacts.apis.io/janction-jp/changelog/janction-jp-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/janction-jp-changelog.yml
- group: auth
  href: https://artifacts.apis.io/janction-jp/authentication/janction-jp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/janction-jp-authentication.yml
- group: design
  href: https://artifacts.apis.io/janction-jp/errors/janction-jp-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/janction-jp-problem-types.yml
- group: design
  href: https://artifacts.apis.io/janction-jp/conformance/janction-jp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/janction-jp-conformance.yml
- group: agent
  href: https://artifacts.apis.io/janction-jp/llms/janction-jp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/janction-jp-llms.txt
- group: agent
  href: https://artifacts.apis.io/janction-jp/mcp/janction-jp-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/janction-jp-mcp.yml
- group: auth
  href: https://artifacts.apis.io/janction-jp/well-known/janction-jp-render-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/janction-jp-render-security.txt
- group: agent
  href: https://artifacts.apis.io/janction-jp/well-known/janction-jp-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/janction-jp-well-known.yml
- group: other
  href: https://artifacts.apis.io/janction-jp/hosts/janction-jp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/janction-jp-hosts.yml
- group: other
  href: https://artifacts.apis.io/janction-jp/vendors/janction-jp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/janction-jp-vendors.yml
- group: build
  href: https://artifacts.apis.io/janction-jp/packages/janction-jp-packages.yml
  title: ''
  type: SDKs
  url: packages/janction-jp-packages.yml
- group: build
  href: https://artifacts.apis.io/janction-jp/packages/janction-jp-packages.yml
  title: ''
  type: Packages
  url: packages/janction-jp-packages.yml
- group: auth
  href: https://artifacts.apis.io/janction-jp/security/janction-jp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/janction-jp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://janction.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://render.janction.jp/
- group: docs
  title: ''
  type: APIReference
  url: https://render.janction.jp/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://render.janction.jp/start
- group: commercial
  title: ''
  type: Pricing
  url: https://render.janction.jp/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://render.janction.jp/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://render.janction.jp/privacy
- group: operate
  title: ''
  type: Support
  url: https://render.janction.jp/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JasmyLab-JANCTION
- group: commercial
  href: https://artifacts.apis.io/janction-jp/terms/janction-jp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/janction-jp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/janction-jp/privacy/janction-jp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/janction-jp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/janction-jp/eligibility/janction-jp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/janction-jp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/janction-jp/ai-preferences/janction-jp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/janction-jp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/janction-jp/data-license/janction-jp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/janction-jp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/jasmylab-janction/janction-render
created: '2026-10-30'
description: JANCTION Render is a cloud GPU rendering service for Blender, offering an HTTP API and MCP server that AI agents can call to render .blend files, scripts, or 3D assets into frames or video. The platform provides free starter keys, per‑GPU‑second pricing, and returns preview verdicts to help improve renders. It supports multiple Blender versions, various file formats, and integrates with AI tools like Claude and ChatGPT.
finops:
- has_sources: true
  method: derived
  name: janction-jp Finops
  primary_unit: ''
  service_category: ''
  slug: janction-jp-finops
  template: true
image: https://render.janction.jp/og/en/index.png
json_schemas:
- name: Body_create_drop_v1_drops_post
  property_count: 3
  slug: janction-jp-body-create-drop-v1-drops-post
- name: Body_upload_assets_v1_files__file_id__assets_post
  property_count: 1
  slug: janction-jp-body-upload-assets-v1-files-file-id-assets-post
- name: Body_upload_file_v1_files_post
  property_count: 1
  slug: janction-jp-body-upload-file-v1-files-post
jsonld:
- class_count: 5
  name: Janction Jp Context
  property_count: 10
  slug: janction-jp-context
layout: provider
mcp_servers:
- description: Remote MCP server at render.janction.jp requiring OAuth.
  name: janction-jp MCP Server
  slug: janction-jp-mcp-yml
modified: '2026-10-30'
name: janction-jp
nav: Providers
network: true
overview: 'janction-jp publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Assets API, Batches API, Billing API, and 22 more. Tagged areas include Company, Rendering, GPU, Blender, and Artificial Intelligence.


  The janction-jp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  janction-jp''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, support, and 30 more developer resources.'
plans:
- name: janction-jp Plans Pricing
  plan_count: 3
  slug: janction-jp-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 1
  name: janction-jp Rate Limits
  slug: janction-jp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: janction-jp API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: janction-jp-rules
score:
  band: strong
  composite: 60.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.78
  coverage:
    artifact_dirs: 45
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 66.9
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/janction-jp/janction-jp-2026-11-03T134119.png
security:
- kind: authentication
  name: janction-jp Authentication
  slug: janction-jp-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: janction-jp Domain Security
  slug: janction-jp-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: render-preview
  slug: render-preview
  url: https://artifacts.apis.io/janction-jp/skills/render-preview.md
slug: janction-jp
tags:
- Company
- Rendering
- GPU
- Blender
- Artificial Intelligence
- Cloud
website: https://janction.jp/
---
