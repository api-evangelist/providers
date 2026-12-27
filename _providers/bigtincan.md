---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 40
  human_in_the_loop: 1
  name: Bigtincan Agentic Access
  operation_count: 78
  slug: bigtincan-agentic-access
  summary_line: 78 operations · 40 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Admin API from Bigtincan — 10 operation(s) for admin.
  name: Bigtincan Admin API
  phrasing_intents:
  - id: get-v1-admin-channels
    intent: List company channels
    question: What company channels exist in Bigtincan Hub?
  - id: patch-v1-admin-channels-by-channel-id
    intent: Rename or reconfigure a company channel
    question: How do I rename a company channel?
  - id: delete-v1-admin-groups-by-group-id
    intent: Delete a company group
    question: How do I delete a company group?
  - id: patch-v1-admin-groups-by-group-id
    intent: Rename or edit a company group
    question: How do I rename a company group?
  - id: get-v1-admin-group-get-by-group-id
    intent: Get a company group
    question: What are the details of a company group?
  - id: delete-v1-admin-groups-by-group-id-users-by-user-id
    intent: Remove a user from a company group
    question: How do I take a user out of a company group?
  - id: get-v1-admin-tabs
    intent: List admin tabs
    question: What admin tabs exist in the company?
  - id: patch-v1-admin-tabs-by-tab-id
    intent: Rename or reconfigure an admin tab
    question: How do I rename an admin tab?
  phrasing_ops: 11
  slug: bigtincan-admin-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Bookmark API from Bigtincan — 1 operation(s) for bookmark.
  name: Bigtincan Bookmark API
  phrasing_intents:
  - id: get-v1-bookmarks
    intent: List my saved bookmarks
    question: Which stories and files have I bookmarked?
  phrasing_ops: 1
  slug: bigtincan-bookmark-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Channel API from Bigtincan — 7 operation(s) for channel.
  name: Bigtincan Channel API
  phrasing_intents:
  - id: get-v1-channel-all
    intent: List channels I can access
    question: Which channels can I see based on my group associations?
  - id: post-v1-channels
    intent: Retrieve channels by ID
    question: How do I fetch several channels at once by their IDs?
  - id: get-v1-admin-channels
    intent: List all company channels
    question: What company-wide channels exist?
  - id: delete-v1-channel-by-channel-id
    intent: Delete a channel
    question: How do I delete a channel?
  - id: patch-v1-channel-by-channel-id
    intent: Rename or update a channel
    question: Can I rename a channel or change its cover art?
  - id: post-v1-channel-personal-add
    intent: Create a personal channel
    question: How do I create a personal channel for myself?
  - id: patch-v1-admin-channels-by-channel-id
    intent: Rename or reassign a company channel
    question: How do I rename a company channel?
  - id: post-v1-1-channel
    intent: Create a company channel
    question: How do I create a new company channel?
  phrasing_ops: 8
  slug: bigtincan-channel-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The CRM API from Bigtincan — 1 operation(s) for crm.
  name: Bigtincan CRM API
  phrasing_intents:
  - id: get-v1-story-crm-recommendation
    intent: Recommend stories for an opportunity
    question: Can I get story recommendations tailored to a specific opportunity stage?
  phrasing_ops: 1
  slug: bigtincan-crm-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Event API from Bigtincan — 1 operation(s) for event.
  name: Bigtincan Event API
  phrasing_intents:
  - id: get-v1-events
    intent: List a user's events
    question: What events has a user attended in a date range?
  phrasing_ops: 1
  slug: bigtincan-event-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The File API from Bigtincan — 4 operation(s) for file.
  name: Bigtincan File API
  phrasing_intents:
  - id: post-v1-files-by-file-perm-id-tags
    intent: Add tags to a file
    question: How do I tag a file so it's easier to find later?
  - id: get-v1-files-by-file-perm-id
    intent: Get a file's details
    question: What are the details of a specific file?
  - id: get-v1-files
    intent: List files in a tab or channel
    question: Which files are in a particular tab or channel?
  - id: get-v1-file-allowed-extensions
    intent: List file types allowed for upload
    question: Which file extensions can I upload to Hub?
  phrasing_ops: 4
  slug: bigtincan-file-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Form API from Bigtincan — 5 operation(s) for form.
  name: Bigtincan Form API
  phrasing_intents:
  - id: get-v1-form-category-all
    intent: List form categories
    question: What form categories are available?
  - id: get-v1-form-all
    intent: List forms
    question: Which forms exist in a category?
  - id: get-v1-form-get-by-form-id
    intent: Get a form
    question: How do I view one form's details?
  - id: get-v1-form-data-by-form-id
    intent: List a form's submissions
    question: Who has submitted a form and what did they send?
  - id: get-v1-form-get-file-by-form-id-by-submission-key-by-filename
    intent: Download a form submission file
    question: How do I download a file a user submitted in a form?
  phrasing_ops: 5
  slug: bigtincan-form-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Group API from Bigtincan — 5 operation(s) for group.
  name: Bigtincan Group API
  phrasing_intents:
  - id: get-v1-group-all
    intent: List groups
    question: Which groups exist in my Hub account?
  - id: post-v1-group
    intent: Create a group
    question: How do I create a new group?
  - id: delete-v1-admin-groups-by-group-id
    intent: Delete a group
    question: How do I delete a group?
  - id: patch-v1-admin-groups-by-group-id
    intent: Rename or edit a group
    question: How do I rename a group?
  - id: put-v1-group-by-group-id-users
    intent: Add users to a group
    question: How do I add users to a group?
  - id: delete-v1-admin-groups-by-group-id-users-by-user-id
    intent: Remove a user from a group
    question: How do I remove a user from a group?
  phrasing_ops: 6
  slug: bigtincan-group-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The History API from Bigtincan — 1 operation(s) for history.
  name: Bigtincan History API
  phrasing_intents:
  - id: post-v1-track-interactions
    intent: Record a user interaction
    question: How do I log a user's interaction with a story?
  phrasing_ops: 1
  slug: bigtincan-history-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Links API from Bigtincan — 1 operation(s) for links.
  name: Bigtincan Links API
  phrasing_intents:
  - id: post-v1-links
    intent: Get a link to a story or file from its URN
    question: How do I get a shareable link to a story or file from its URN?
  phrasing_ops: 1
  slug: bigtincan-links-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Public File Share API from Bigtincan — 3 operation(s) for public file share.
  name: Bigtincan Public File Share API
  phrasing_intents:
  - id: get-v1-shares
    intent: List a user's file shares
    question: Which file shares have I created?
  - id: post-v1-shares
    intent: Create a file share
    question: How do I share a file with a link?
  - id: get-v1-shares-by-share-id
    intent: Get a file share
    question: What files are in a share?
  - id: delete-v1-shares-by-share-id
    intent: Delete a file share
    question: How do I revoke a share I no longer want?
  - id: put-v1-shares-by-share-id-files-by-file-id
    intent: Add a file to a share
    question: How do I put a file into an existing share?
  - id: delete-v1-shares-by-share-id-files-by-file-id
    intent: Remove a file from a share
    question: How do I take a file out of a share?
  phrasing_ops: 6
  slug: bigtincan-public-file-share-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Search API from Bigtincan — 2 operation(s) for search.
  name: Bigtincan Search API
  phrasing_intents:
  - id: get-v1-3-search-files
    intent: Search files in the Hub
    question: How do I find files in the Hub by keyword?
  - id: get-v1-3-search-stories
    intent: Search stories in the Hub
    question: How do I search stories in the Hub?
  phrasing_ops: 2
  slug: bigtincan-search-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Settings API from Bigtincan — 1 operation(s) for settings.
  name: Bigtincan Settings API
  phrasing_intents:
  - id: get-v1-settings
    intent: Get Hub settings
    question: What settings are configured on my Hub?
  phrasing_ops: 1
  slug: bigtincan-settings-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Story API from Bigtincan — 11 operation(s) for story.
  name: Bigtincan Story API
  phrasing_intents:
  - id: post-v1-story-add-tag-by-story-perm-id
    intent: Tag a story
    question: How do I tag a story by its perm ID?
  - id: delete-v1-story-archive-by-revision-id
    intent: Archive a story
    question: How do I archive a story by its revision ID?
  - id: post-v1-story-comment-by-revision-id
    intent: Comment on a story
    question: How do I comment on a story?
  - id: get-v1-story-search
    intent: Find stories (deprecated)
    question: How do I search stories with the legacy story search endpoint?
  - id: post-v1-story-share-by-revision-id
    intent: Share a story
    question: How do I email a story to colleagues?
  - id: post-v1-story-upload-file
    intent: Upload a file to a story
    question: How do I attach a file to a story?
  - id: get-v1-story-by-story-perm-id-widgets
    intent: Get a story's template widgets
    question: What widgets are in a story's template?
  - id: get-v1-1-story-get-by-story-perm-id
    intent: Retrieve a story (v1.1)
    question: How do I fetch a story by its perm ID with the v1.1 endpoint?
  phrasing_ops: 11
  slug: bigtincan-story-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Tab API from Bigtincan — 7 operation(s) for tab.
  name: Bigtincan Tab API
  phrasing_intents:
  - id: get-v1-tab-all
    intent: List tabs in my groups
    question: Which tabs can I see in my group?
  - id: get-v1-admin-tabs
    intent: List all tabs as an admin
    question: As an admin, how do I see every tab?
  - id: post-v1-tab
    intent: Create a tab
    question: How do I create a new tab?
  - id: put-v1-tabs-by-tab-id-channels-by-channel-id-groups
    intent: Add groups to a tab-channel
    question: How do I make a tab-channel visible to a group?
  - id: delete-v1-tabs-by-tab-id-channels-by-channel-id-groups-by-group-id
    intent: Remove a group from a tab-channel
    question: How do I stop a group from seeing a tab-channel?
  - id: delete-v1-tab-by-tab-id
    intent: Delete a tab
    question: How do I delete a tab?
  - id: patch-v1-admin-tabs-by-tab-id
    intent: Rename or relabel a tab
    question: How do I rename a tab?
  phrasing_ops: 7
  slug: bigtincan-tab-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The Tag API from Bigtincan — 1 operation(s) for tag.
  name: Bigtincan Tag API
  phrasing_intents:
  - id: get-v1-tags
    intent: List company tags
    question: What tags are defined in my company?
  phrasing_ops: 1
  slug: bigtincan-tag-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The User API from Bigtincan — 6 operation(s) for user.
  name: Bigtincan User API
  phrasing_intents:
  - id: delete-v1-user-by-user-id
    intent: Delete a user
    question: How do I remove a user from the platform?
  - id: patch-v1-user-change-password
    intent: Change the current user's password
    question: How do I change my own password?
  - id: patch-v1-user-forgot-password
    intent: Send a password reset email
    question: How do I send a password reset email to a user?
  - id: get-v1-user-me
    intent: Get information about the current user
    question: What profile details are available for the user I'm logged in as?
  - id: get-v1-user-by-user-id-metadata
    intent: Get a user's metadata
    question: How do I read the metadata stored on a user?
  - id: patch-v1-user-by-user-id-metadata
    intent: Replace a user's metadata
    question: How do I overwrite all metadata on a user?
  - id: post-v1-1-user
    intent: Create a new user
    question: How do I add a new user to the platform?
  - id: patch-v1-1-user
    intent: Update an existing user
    question: How do I change an existing user's details?
  phrasing_ops: 8
  slug: bigtincan-user-api
- baseURL: https://pubapi.bigtincan.com
  baseurl_source: declared
  description: The User Metadata API from Bigtincan — 2 operation(s) for user metadata.
  name: Bigtincan User Metadata API
  phrasing_intents:
  - id: get-v1-user-metadata
    intent: List user metadata across the platform
    question: How do I get metadata for every user in the platform?
  - id: get-v1-user-by-user-id-metadata
    intent: Get one user's metadata
    question: How do I fetch the metadata for a single user?
  - id: patch-v1-user-by-user-id-metadata
    intent: Replace a user's metadata
    question: How do I overwrite a user's metadata with a new set?
  phrasing_ops: 3
  slug: bigtincan-user-metadata-api
artifact_total: 55
common:
- group: design
  href: https://artifacts.apis.io/bigtincan/rules/bigtincan-rules.yml
  title: ''
  type: Spectral
  url: rules/bigtincan-rules.yml
- group: design
  href: https://artifacts.apis.io/bigtincan/json-ld/bigtincan-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bigtincan-context.jsonld
- group: design
  href: https://artifacts.apis.io/bigtincan/vocabulary/bigtincan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bigtincan-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bigtincan/lifecycle/bigtincan-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/bigtincan-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/bigtincan/hosts/bigtincan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigtincan-hosts.yml
- group: build
  href: https://artifacts.apis.io/bigtincan/integrations/bigtincan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bigtincan-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bigtincan/vendors/bigtincan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bigtincan-vendors.yml
- group: other
  href: https://artifacts.apis.io/bigtincan/capabilities/bigtincan-capability-edges.yml
  title: Bigtincan Business Capability Map
  type: CapabilityMap
  url: capabilities/bigtincan-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bigtincan/agentic-access/bigtincan-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigtincan-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigtincan/authentication/bigtincan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigtincan-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bigtincan/security/bigtincan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bigtincan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bigtincan/security/bigtincan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigtincan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigtincan.com/
- group: docs
  title: ''
  type: Documentation
  url: https://pubapi.bigtincan.com/doc/interactive/
- group: docs
  title: ''
  type: APIReference
  url: https://pubapi.bigtincan.com/doc/interactive/
- group: docs
  href: https://artifacts.apis.io/bigtincan/openapi/_original/bigtincan-hub-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/bigtincan-hub-api-openapi.json
- group: other
  href: https://artifacts.apis.io/bigtincan/overlays/bigtincan-hub-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bigtincan-hub-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/bigtincan/conventions/bigtincan-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bigtincan-conventions.yml
- group: design
  href: https://artifacts.apis.io/bigtincan/errors/bigtincan-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bigtincan-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bigtincan/data-model/bigtincan-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bigtincan-data-model.yml
- group: design
  href: https://artifacts.apis.io/bigtincan/lifecycle/bigtincan-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bigtincan-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bigtincan/changelog/bigtincan-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bigtincan-changelog.yml
- group: design
  href: https://artifacts.apis.io/bigtincan/conformance/bigtincan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigtincan-conformance.yml
- group: auth
  href: https://artifacts.apis.io/bigtincan/conformance/bigtincan-conformance.yml
  title: ''
  type: Compliance
  url: conformance/bigtincan-conformance.yml
- group: build
  href: https://artifacts.apis.io/bigtincan/packages/bigtincan-packages.yml
  title: ''
  type: Packages
  url: packages/bigtincan-packages.yml
- group: build
  href: https://artifacts.apis.io/bigtincan/packages/bigtincan-packages.yml
  title: ''
  type: SDKs
  url: packages/bigtincan-packages.yml
- group: agent
  href: https://artifacts.apis.io/bigtincan/mcp/bigtincan-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bigtincan-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bigtincan/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bigtincan.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bigtincan.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigtincan.com/
- group: start
  title: ''
  type: SignUp
  url: https://identity.bigtincan.com
- group: start
  title: ''
  type: Login
  url: https://identity.bigtincan.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigtincan.com/eula/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigtincan.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.bigtincan.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.bigtincan.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bigtincan
- group: other
  title: ''
  type: X
  url: https://x.com/bigtincan
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bigtincan.com/get-started/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bigtincan.com/company/newsroom/
- group: auth
  title: ''
  type: Security
  url: https://www.bigtincan.com/platform/security/
- group: operate
  title: What's New (Bigtincan Help Center)
  type: ChangeLog
  url: https://help.bigtincan.com/hc/en-us/articles/38235442565010
- group: company
  title: ''
  type: AboutUs
  url: https://www.bigtincan.com/company/
- group: company
  title: ''
  type: Careers
  url: https://www.bigtincan.com/company/careers/
- group: company
  title: ''
  type: Partners
  url: https://www.bigtincan.com/company/partners/
- group: build
  title: ''
  type: Integrations
  url: https://www.bigtincan.com/integrations/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@bigtincanofficial
- group: commercial
  href: https://artifacts.apis.io/bigtincan/plans/bigtincan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bigtincan-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/bigtincan/finops/bigtincan-finops.yml
  title: ''
  type: FinOps
  url: finops/bigtincan-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bigtincan/terms/bigtincan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigtincan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigtincan/privacy/bigtincan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigtincan-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bigtincan/eligibility/bigtincan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigtincan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bigtincan/ai-preferences/bigtincan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bigtincan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bigtincan/data-license/bigtincan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigtincan-data-license.yml
created: '2026-06-13'
description: Bigtincan is an AI-powered sales enablement platform that helps customer-facing teams deliver personalized, measurable buying experiences, combining sales content management, training and coaching (sales readiness), buyer engagement analytics, digital sales rooms and CRM content sync. Its Hub Public API (pubapi.bigtincan.com) exposes REST operations for stories, channels, tabs, files, forms, groups, users, search and events. Bigtincan's own site states that Bigtincan and Showpad are now together building a combined revenue effectiveness solution, and its trust center is branded Showpad + Bigtincan.
finops:
- has_sources: true
  method: derived
  name: Bigtincan Finops
  primary_unit: ''
  service_category: ''
  slug: bigtincan-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigtincan.png
json_schemas:
- name: Add_Comment_Request
  property_count: 2
  slug: bigtincan-add-comment-request
- name: Add_Group_Request
  property_count: 3
  slug: bigtincan-add-group-request
- name: Add_Group_To_Tab_Request
  property_count: 0
  slug: bigtincan-add-group-to-tab-request
- name: Add_Personal_Channel_Request
  property_count: 2
  slug: bigtincan-add-personal-channel-request
- name: Add_Public_Channel_Request
  property_count: 6
  slug: bigtincan-add-public-channel-request
- name: Add_Story_Request
  property_count: 18
  slug: bigtincan-add-story-request
- name: Add_Tab_Request
  property_count: 2
  slug: bigtincan-add-tab-request
- name: Add_tags_to_file
  property_count: 0
  slug: bigtincan-add-tags-to-file
- name: Add_User_Request
  property_count: 15
  slug: bigtincan-add-user-request
- name: Add_User_to_Group_Request
  property_count: 0
  slug: bigtincan-add-user-to-group-request
- name: Change_Password_Request
  property_count: 2
  slug: bigtincan-change-password-request
- name: Create_Share_Request
  property_count: 2
  slug: bigtincan-create-share-request
- name: Get_Channels_Request
  property_count: 1
  slug: bigtincan-get-channels-request
- name: Get_links_from_URN
  property_count: 1
  slug: bigtincan-get-links-from-urn
- name: Modify_channel_request
  property_count: 5
  slug: bigtincan-modify-channel-request
- name: Modify_Group_Request
  property_count: 3
  slug: bigtincan-modify-group-request
- name: Modify_tab_request
  property_count: 3
  slug: bigtincan-modify-tab-request
- name: Record_Interaction_Request
  property_count: 2
  slug: bigtincan-record-interaction-request
- name: Reset_Password_Request
  property_count: 1
  slug: bigtincan-reset-password-request
- name: Share_Story_Request
  property_count: 6
  slug: bigtincan-share-story-request
- name: Update_channel_Request
  property_count: 3
  slug: bigtincan-update-channel-request
- name: Update_Story_Request
  property_count: 21
  slug: bigtincan-update-story-request
- name: Update_User_Metadata_Request
  property_count: 0
  slug: bigtincan-update-user-metadata-request
- name: Update_User_Request
  property_count: 16
  slug: bigtincan-update-user-request
jsonld:
- class_count: 25
  name: Bigtincan Context
  property_count: 67
  slug: bigtincan-context
layout: provider
modified: '2026-10-21'
name: Bigtincan
nav: Providers
network: true
overview: 'Bigtincan publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Admin API, Bookmark API, Channel API, and 15 more. Tagged areas include Sales Enablement, Content Management, Training, Coaching, and Buyer Engagement.


  The Bigtincan catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bigtincan''s developer surface includes authentication, documentation, API reference, changelog, engineering blog, pricing, signup flow, and 48 more developer resources.'
plans:
- name: Bigtincan Plans Pricing
  plan_count: 5
  slug: bigtincan-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Bigtincan Rate Limits
  slug: bigtincan-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Bigtincan API Rules
  rule_count: 16
  severity_counts:
    error: 12
    hint: 0
    info: 2
    warn: 2
  slug: bigtincan-rules
scopes:
- name: Bigtincan Scopes
  scope_count: 0
  slug: bigtincan-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.96
      facet: regulatory
      mean: 15.1
      score: 41.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.03
  coverage:
    artifact_dirs: 42
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 22.0
    contract_quality: 62.2
    developer_ergonomics: 55.2
    discoverability: 67.9
    operational_transparency: 45.2
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bigtincan/bigtincan-2026-06-20T173235.png
security:
- kind: authentication
  name: Bigtincan Authentication
  slug: bigtincan-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Bigtincan Domain Security
  slug: bigtincan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bigtincan Trust Center
  slug: bigtincan-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: bigtincan-provision-users-and-access
  slug: bigtincan-provision-users-and-access
  url: https://artifacts.apis.io/bigtincan/skills/bigtincan-provision-users-and-access.md
- name: bigtincan-publish-story
  slug: bigtincan-publish-story
  url: https://artifacts.apis.io/bigtincan/skills/bigtincan-publish-story.md
- name: bigtincan-share-content-externally
  slug: bigtincan-share-content-externally
  url: https://artifacts.apis.io/bigtincan/skills/bigtincan-share-content-externally.md
slug: bigtincan
tags:
- Sales Enablement
- Content Management
- Training
- Coaching
- Buyer Engagement
- Analytics
- CRM Integration
- Digital Sales Rooms
website: https://www.bigtincan.com/
---
