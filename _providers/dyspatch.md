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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 73
  human_in_the_loop: 0
  name: Dyspatch Agentic Access
  operation_count: 131
  slug: dyspatch-agentic-access
  summary_line: 131 operations · 73 acting
api_count: 1
apis:
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Blocks API from Dyspatch — 6 operation(s) for blocks.
  name: Dyspatch Blocks API
  phrasing_intents:
  - id: getBlocks
    intent: List all blocks
    question: What blocks are available in Dyspatch?
  - id: getBlock
    intent: Get a block by ID
    question: How do I fetch one block's details by its ID?
  - id: getLocalizationsForBlock
    intent: List a block's localization metadata
    question: Which languages have localization metadata for a block?
  - id: getBlockLocalizationKeys
    intent: List keys needing translation for a block
    question: Which values in a block need to be translated?
  - id: saveBlockLocalization
    intent: Create or rename a block's localization
    question: How do I add a new language to a block's localization?
  - id: deleteBlockLocalization
    intent: Remove a block's localization
    question: How do I delete a language from a block's localization?
  - id: getBlockTranslations
    intent: Get a block's translations for a language
    question: How do I read the translated values of a block in a given language?
  - id: setBlockTranslations
    intent: Replace a block's translations for a language
    question: How do I overwrite all translations for a block in one language?
  phrasing_ops: 8
  slug: dyspatch-blocks-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Customer Profiles contain JSON data that can be used for template personalization. Each profile can be associated with one or more workspaces, or none, and contains structured data content.
  name: Dyspatch Customer Profiles API
  phrasing_intents:
  - id: listCustomerProfiles
    intent: List customer profiles
    question: Which customer profiles exist in my Dyspatch organization?
  - id: getCustomerProfileById
    intent: Get a customer profile
    question: How do I read the JSON data stored in a customer profile?
  phrasing_ops: 2
  slug: dyspatch-customer-profiles-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Drafts API
  phrasing_intents:
  - id: getDrafts
    intent: List email drafts
    question: Which email drafts exist in my Dyspatch organization?
  - id: submitDraftForApproval
    intent: Submit a draft for review
    question: How do I send an email draft to a reviewer?
  - id: approveDraft
    intent: Approve a draft in review
    question: How do I approve a draft that reviewers are waiting on?
  - id: approveDraftForAll
    intent: Approve a draft for all reviewers
    question: How do I approve a draft so every reviewer gets it?
  - id: rejectDraft
    intent: Reject a draft in review
    question: How do I send a draft back to the author?
  - id: duplicateDraft
    intent: Copy an email draft
    question: How do I make a copy of an email draft with a new name?
  - id: lockDraftForTranslation
    intent: Lock a draft for translation
    question: How do I stop edits while a draft is being translated?
  - id: unlockDraftForTranslation
    intent: Unlock a draft after translation
    question: How do I allow edits on a draft once translation is done?
  phrasing_ops: 16
  slug: dyspatch-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Live Activity Drafts API
  phrasing_intents:
  - id: getLiveActivityDrafts
    intent: List Live Activity drafts
    question: Which Live Activity drafts exist in my organization?
  - id: submitLiveActivityDraftForApproval
    intent: Submit a Live Activity draft for review
    question: How do I send a Live Activity draft to reviewers?
  - id: approveLiveActivityDraft
    intent: Approve a Live Activity draft
    question: Can I approve a Live Activity draft that reviewers are still reviewing?
  - id: approveLiveActivityDraftForAll
    intent: Approve a Live Activity draft for all reviewers
    question: Is there a way to approve a Live Activity draft without waiting for each reviewer?
  - id: rejectLiveActivityDraft
    intent: Reject a Live Activity draft
    question: How do I turn down a Live Activity draft in review?
  - id: duplicateLiveActivityDraft
    intent: Duplicate a Live Activity draft
    question: Can I make a copy of a Live Activity draft with a new name?
  - id: lockLiveActivityDraftForTranslation
    intent: Lock a Live Activity draft for translation
    question: How do I stop edits while a Live Activity draft is being translated?
  - id: unlockLiveActivityDraftForTranslation
    intent: Unlock a Live Activity draft for translation
    question: How do I allow edits again after a Live Activity draft's translation is done?
  phrasing_ops: 16
  slug: dyspatch-live-activity-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Live Activity Localizations API
  phrasing_intents:
  - id: getLiveActivityPublishedLocalizationById
    intent: Get a published Live Activity localization
    question: What does a published Live Activity localization contain?
  - id: getLiveActivityDraftLocalizationById
    intent: Get a draft Live Activity localization
    question: Can I read a Live Activity localization from a draft?
  phrasing_ops: 2
  slug: dyspatch-live-activity-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Live Activity Templates are the Live Activity templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list en
  name: Dyspatch Live Activity Templates API
  phrasing_intents:
  - id: getLiveActivityTemplates
    intent: List published Live Activity templates
    question: Which Live Activity templates have been published?
  - id: getLiveActivityTemplateById
    intent: Get a published Live Activity template
    question: How do I fetch a Live Activity template by ID?
  - id: renderLiveActivityTemplate
    intent: Render a Live Activity template
    question: How do I render a Live Activity template with my data?
  - id: renderLiveActivityTemplateByLCID
    intent: Render a localized Live Activity template
    question: How do I render a Live Activity template in a specific language?
  phrasing_ops: 4
  slug: dyspatch-live-activity-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Localizations API
  phrasing_intents:
  - id: getPublishedLocalizationById
    intent: Get published localization content
    question: How do I get the published content for a localization in a given language?
  - id: getDraftLocalizationById
    intent: Get a draft localization
    question: How do I fetch a draft localization before it is published?
  phrasing_ops: 2
  slug: dyspatch-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Push Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Push Drafts API
  phrasing_intents:
  - id: getPushDrafts
    intent: List push message drafts
    question: Which push message drafts are sitting in my Dyspatch organization?
  - id: submitPushDraftForApproval
    intent: Submit a push draft for review
    question: How do I send a push draft to reviewers?
  - id: approvePushDraft
    intent: Approve a push draft in review
    question: How do I approve a push draft that reviewers are waiting on?
  - id: approvePushDraftForAll
    intent: Approve a push draft for all reviewers
    question: Can I approve a push draft so every reviewer gets it at once?
  - id: rejectPushDraft
    intent: Reject a push draft in review
    question: How do I turn down a push draft reviewers are reviewing?
  - id: duplicatePushDraft
    intent: Copy a push draft with a new name
    question: Can I make a copy of a push draft with a different name?
  - id: lockPushDraftForTranslation
    intent: Lock a push draft for translation
    question: How do I stop edits on a push draft while it is being translated?
  - id: unlockPushDraftForTranslation
    intent: Unlock a push draft after translation
    question: How do I allow edits on a push draft after translations are done?
  phrasing_ops: 16
  slug: dyspatch-push-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Push Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Push Localizations API
  phrasing_intents:
  - id: getPushPublishedLocalizationById
    intent: Get a published push localization
    question: How do I fetch the published push content for a localization ID?
  - id: getPushDraftLocalizationById
    intent: Get a draft push localization
    question: How do I read a draft of a push localization?
  phrasing_ops: 2
  slug: dyspatch-push-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: 'Push Templates are the Push templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate '
  name: Dyspatch Push Templates API
  phrasing_intents:
  - id: getPushTemplates
    intent: List push templates
    question: Which push templates are published?
  - id: getPushTemplateById
    intent: Get a push template
    question: How do I fetch a push template by ID?
  - id: renderPushTemplate
    intent: Render a push template
    question: How do I render a push template with data?
  - id: renderPushTemplateByLCID
    intent: Render a localized push template
    question: How do I render a push template for a specific language?
  phrasing_ops: 4
  slug: dyspatch-push-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch SMS Drafts API
  phrasing_intents:
  - id: getSMSDrafts
    intent: List SMS drafts
    question: Which SMS drafts are sitting in my Dyspatch organization?
  - id: submitSMSDraftForApproval
    intent: Submit an SMS draft for approval
    question: How do I send an SMS draft to reviewers?
  - id: approveSMSDraft
    intent: Approve an SMS draft in review
    question: How do I approve an SMS draft that reviewers are reviewing?
  - id: approveSMSDraftForAll
    intent: Approve an SMS draft for all reviewers
    question: How do I approve an SMS draft so every reviewer gets it?
  - id: rejectSMSDraft
    intent: Reject an SMS draft in review
    question: How do I reject an SMS draft reviewers are reviewing?
  - id: duplicateSMSDraft
    intent: Duplicate an SMS draft
    question: How do I make a copy of an SMS draft with a new name?
  - id: lockSMSDraftForTranslation
    intent: Lock an SMS draft for translation
    question: How do I lock an SMS draft so no one edits it while it's being translated?
  - id: unlockSMSDraftForTranslation
    intent: Unlock an SMS draft for translation
    question: How do I unlock an SMS draft so I can edit it again?
  phrasing_ops: 16
  slug: dyspatch-sms-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch SMS Localizations API
  phrasing_intents:
  - id: getSMSPublishedLocalizationById
    intent: Get published SMS localization content
    question: What does a customer see in their SMS when a published localization is sent?
  - id: getSMSDraftLocalizationById
    intent: Get a draft SMS localization
    question: Can I read the draft version of an SMS localization before it is published?
  phrasing_ops: 2
  slug: dyspatch-sms-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: SMS Templates are the SMS templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate th
  name: Dyspatch SMS Templates API
  phrasing_intents:
  - id: getSMSTemplates
    intent: List published SMS templates
    question: Which SMS templates have I published?
  - id: getSMSTemplateById
    intent: Get an SMS template
    question: How do I fetch an SMS template by its ID?
  - id: renderSMSTemplate
    intent: Render an SMS template with values
    question: How do I preview an SMS message before sending it using a template and my own variables?
  - id: renderSMSTemplateByLCID
    intent: Render a localized SMS template
    question: How do I render an SMS template in a specific language?
  phrasing_ops: 4
  slug: dyspatch-sms-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Tags are a way of categorizing your resources (template and drafts) with helpful identifying information. You can decide what tags are useful for you, managing a master list of available tags and assi
  name: Dyspatch Tags API
  phrasing_intents:
  - id: assignTagsToResource
    intent: Add tags to a template or draft
    question: How do I tag a template so it shows up in a filter?
  - id: unassignTagsFromResource
    intent: Remove tags from a template or draft
    question: How do I untag a template so it no longer matches a filter?
  - id: getTags
    intent: List all tags in the organization
    question: What tags exist across my whole organization?
  - id: getTagById
    intent: Look up a tag by ID
    question: What name and type does a particular tag have?
  - id: createTag
    intent: Create a new tag
    question: How do I create a new tag for organizing templates?
  - id: updateTag
    intent: Update an existing tag
    question: How do I rename an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I delete a tag I no longer use?
  phrasing_ops: 7
  slug: dyspatch-tags-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Templates are the email templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterate thro
  name: Dyspatch Templates API
  phrasing_intents:
  - id: getTemplates
    intent: List published email templates
    question: Which email templates are published and ready to use?
  - id: getTemplateById
    intent: Get a published template
    question: How do I fetch the compiled content of a published template?
  - id: renderTemplate
    intent: Render a template into HTML
    question: How do I turn template variables into rendered HTML?
  - id: renderTemplateByLCID
    intent: Render a localized template
    question: How do I render a template in a specific language?
  phrasing_ops: 4
  slug: dyspatch-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Themes API from Dyspatch — 2 operation(s) for themes.
  name: Dyspatch Themes API
  phrasing_intents:
  - id: listThemes
    intent: List organization themes
    question: What themes are available to my organization?
  - id: getThemeById
    intent: Get a theme by ID
    question: How do I fetch one theme by its ID?
  phrasing_ops: 2
  slug: dyspatch-themes-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Drafts represent unpublished versions of templates that are still mutable. There could be many in progress drafts for a template.
  name: Dyspatch Voice Drafts API
  phrasing_intents:
  - id: getVoiceDrafts
    intent: List voice drafts
    question: Which voice drafts are in my organization?
  - id: submitVoiceDraftForApproval
    intent: Submit a voice draft for approval
    question: How do I send a voice draft to reviewers?
  - id: approveVoiceDraft
    intent: Approve a voice draft
    question: How do I approve a voice draft that reviewers are reviewing?
  - id: approveVoiceDraftForAll
    intent: Approve a voice draft for all reviewers
    question: Can I approve a voice draft so every reviewer gets it?
  - id: rejectVoiceDraft
    intent: Reject a voice draft
    question: How do I send a voice draft back to the designer?
  - id: duplicateVoiceDraft
    intent: Duplicate a voice draft
    question: How do I make a copy of a voice draft with a new name?
  - id: lockVoiceDraftForTranslation
    intent: Lock a voice draft for translation
    question: How do I stop edits on a voice draft while it is being translated?
  - id: unlockVoiceDraftForTranslation
    intent: Unlock a voice draft after translation
    question: How do I unlock a voice draft so it can be edited again?
  phrasing_ops: 16
  slug: dyspatch-voice-drafts-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Localization objects are the same as Template objects except they contain localized content. If your account is using localizations then use this instead of the compiled Template object.
  name: Dyspatch Voice Localizations API
  phrasing_intents:
  - id: getVoicePublishedLocalizationById
    intent: Get a published voice localization
    question: How do I get the published voice localization for a given ID?
  - id: getVoiceDraftLocalizationById
    intent: Get a draft voice localization
    question: How do I read a draft localization of a voice message?
  phrasing_ops: 2
  slug: dyspatch-voice-localizations-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: Voice Templates are the Voice templates found in your Dyspatch account. Only the published Template Draft is returned. A typical integration will start with using the Templates list endpoint to iterat
  name: Dyspatch Voice Templates API
  phrasing_intents:
  - id: getVoiceTemplates
    intent: List published voice templates
    question: Which voice templates have been published?
  - id: getVoiceTemplateById
    intent: Get a published voice template
    question: How do I fetch one published voice template?
  - id: renderVoiceTemplate
    intent: Render a voice template
    question: How do I render a voice template with my own data?
  - id: renderVoiceTemplateByLCID
    intent: Render a localized voice template
    question: Can I render a voice template for a specific language?
  phrasing_ops: 4
  slug: dyspatch-voice-templates-api
- baseURL: https://api.dyspatch.io
  baseurl_source: declared
  description: The Workspaces API from Dyspatch — 2 operation(s) for workspaces.
  name: Dyspatch Workspaces API
  phrasing_intents:
  - id: listWorkspaces
    intent: List all workspaces
    question: Which workspaces exist in Dyspatch?
  - id: listFolder
    intent: List the sub-folders of a folder
    question: What folders are inside a given folder?
  phrasing_ops: 2
  slug: dyspatch-workspaces-api
artifact_total: 55
asyncapis:
- description: ''
  name: Dyspatch Webhooks
  slug: dyspatch-webhooks
collections:
- collection_type: open
  name: Dyspatch Blocks API
  slug: open-dyspatch-blocks-api
- collection_type: open
  name: Dyspatch Blocks Customer Profiles API
  slug: open-dyspatch-customer-profiles-api
- collection_type: open
  name: Dyspatch Blocks Drafts API
  slug: open-dyspatch-drafts-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Drafts API
  slug: open-dyspatch-live-activity-drafts-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Localizations API
  slug: open-dyspatch-live-activity-localizations-api
- collection_type: open
  name: Dyspatch Blocks Live Activity Templates API
  slug: open-dyspatch-live-activity-templates-api
- collection_type: open
  name: Dyspatch Blocks Localizations API
  slug: open-dyspatch-localizations-api
- collection_type: open
  name: Dyspatch Blocks Push Drafts API
  slug: open-dyspatch-push-drafts-api
- collection_type: open
  name: Dyspatch Blocks Push Localizations API
  slug: open-dyspatch-push-localizations-api
- collection_type: open
  name: Dyspatch Blocks Push Templates API
  slug: open-dyspatch-push-templates-api
- collection_type: open
  name: Dyspatch Blocks SMS Drafts API
  slug: open-dyspatch-sms-drafts-api
- collection_type: open
  name: Dyspatch Blocks SMS Localizations API
  slug: open-dyspatch-sms-localizations-api
- collection_type: open
  name: Dyspatch Blocks SMS Templates API
  slug: open-dyspatch-sms-templates-api
- collection_type: open
  name: Dyspatch Blocks Tags API
  slug: open-dyspatch-tags-api
- collection_type: open
  name: Dyspatch Blocks Templates API
  slug: open-dyspatch-templates-api
- collection_type: open
  name: Dyspatch Blocks Themes API
  slug: open-dyspatch-themes-api
- collection_type: open
  name: Dyspatch Blocks Voice Drafts API
  slug: open-dyspatch-voice-drafts-api
- collection_type: open
  name: Dyspatch Blocks Voice Localizations API
  slug: open-dyspatch-voice-localizations-api
- collection_type: open
  name: Dyspatch Blocks Voice Templates API
  slug: open-dyspatch-voice-templates-api
- collection_type: open
  name: Dyspatch Blocks Workspaces API
  slug: open-dyspatch-workspaces-api
common:
- group: other
  href: https://artifacts.apis.io/dyspatch/capabilities/dyspatch-capability-edges.yml
  title: Dyspatch Business Capability Map
  type: CapabilityMap
  url: capabilities/dyspatch-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/dyspatch/overview
- group: company
  title: ''
  type: BlogRSS
  url: https://www.dyspatch.io/feed/
- group: company
  title: ''
  type: Website
  url: https://www.dyspatch.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.dyspatch.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dyspatch.io
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dyspatch.io/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dyspatch.io/administration/creating_api_keys/
- group: company
  title: ''
  type: Blog
  url: https://www.dyspatch.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dyspatch.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.dyspatch.io/
- group: start
  title: ''
  type: Login
  url: https://app.dyspatch.io/
- group: operate
  title: ''
  type: Support
  url: https://docs.dyspatch.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dyspatch.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dyspatch.io/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getdyspatch
- group: operate
  title: ''
  type: StatusPage
  url: https://status.dyspatch.io
- group: operate
  href: https://artifacts.apis.io/dyspatch/changelog/dyspatch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dyspatch-changelog.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/lifecycle/dyspatch-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/dyspatch-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/authentication/dyspatch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dyspatch-authentication.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/conventions/dyspatch-conventions.yml
  title: ''
  type: Conventions
  url: conventions/dyspatch-conventions.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/errors/dyspatch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dyspatch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/data-model/dyspatch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dyspatch-data-model.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/conformance/dyspatch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dyspatch-conformance.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/overlays/dyspatch-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/dyspatch-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/dyspatch/packages/dyspatch-packages.yml
  title: ''
  type: Packages
  url: packages/dyspatch-packages.yml
- group: build
  href: https://artifacts.apis.io/dyspatch/packages/dyspatch-packages.yml
  title: ''
  type: SDKs
  url: packages/dyspatch-packages.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/mcp/dyspatch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dyspatch-mcp.yml
- group: build
  href: https://artifacts.apis.io/dyspatch/mcp/dyspatch-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dyspatch-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/llms/dyspatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dyspatch-llms.txt
- group: commercial
  href: https://artifacts.apis.io/dyspatch/plans/dyspatch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dyspatch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dyspatch/rate-limits/dyspatch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dyspatch-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/dyspatch/asyncapi/dyspatch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dyspatch-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/well-known/dyspatch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dyspatch-security.txt
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dyspatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dyspatch-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dyspatch/security/dyspatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dyspatch-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dyspatch/agentic-access/dyspatch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dyspatch-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dyspatch/terms/dyspatch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dyspatch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/privacy/dyspatch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dyspatch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dyspatch/eligibility/dyspatch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dyspatch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dyspatch/ai-preferences/dyspatch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dyspatch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dyspatch/data-license/dyspatch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dyspatch-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getdyspatch/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getdyspatch/email-campaign-brief
created: '2026-07-17'
description: Dyspatch is an email template management and production platform that lets marketing, design, and engineering teams build, collaborate on, approve, localize, and publish transactional and marketing messages without hand-coding HTML. Content is authored in DML (Dyspatch Markup Language) using a modular, no-code drag-and-drop builder with reusable blocks and themes, then published to any ESP (Salesforce, HubSpot, Braze, Marketo, and others). Dyspatch also covers SMS, push, voice, and Live Activity messages, AMP for Email, and large-scale localization across hundreds of languages. The public REST API at api.dyspatch.io exposes published templates, drafts with an approval workflow, localizations and translations, customer profiles, themes, blocks, and tags, and is versioned by date through the Accept header. Dyspatch ships official OpenAPI-generated SDKs for six languages, a published MCP server, webhooks, and Agent Skills. Dyspatch is backed by Y Combinator.
finops:
- has_sources: true
  method: derived
  name: Dyspatch Finops
  primary_unit: subscription
  service_category: ''
  slug: dyspatch-finops
  template: false
image: https://www.dyspatch.io/wp-content/uploads/2025/04/fb-share-1.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 35 tools listed.
  name: Dyspatch MCP Server
  slug: dyspatch
modified: '2026-10-06'
name: Dyspatch
nav: Providers
network: true
overview: 'Dyspatch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Blocks API, Customer Profiles API, Drafts API, and 17 more. Tagged areas include Company, Email, Email Templates, Marketing, and Messaging.


  The Dyspatch catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Dyspatch''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 39 more developer resources.'
plans:
- name: Dyspatch Plans Pricing
  plan_count: 3
  slug: dyspatch-plans-pricing
- name: Dyspatch Price Estimates
  plan_count: 0
  slug: dyspatch-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Dyspatch Rate Limits
  slug: dyspatch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Dyspatch API Rules
  rule_count: 65
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 9
  slug: dyspatch-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.92
      facet: regulatory
      mean: 20.4
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 59.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.91
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 18.2
    contract_quality: 64.1
    developer_ergonomics: 65.7
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/dyspatch/dyspatch-2026-07-25T212608.png
security:
- kind: authentication
  name: Dyspatch Authentication
  slug: dyspatch-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Dyspatch Domain Security
  slug: dyspatch-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dyspatch Vulnerability Disclosure
  slug: dyspatch-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 4
skills:
- name: Move a Dyspatch draft through approval
  slug: dyspatch-approve-and-publish-draft
  url: https://artifacts.apis.io/dyspatch/skills/dyspatch-approve-and-publish-draft.md
- name: email-campaign-brief-dyspatch
  slug: dyspatch-email-campaign-brief
  url: https://artifacts.apis.io/dyspatch/skills/dyspatch-email-campaign-brief.md
- name: Localize a Dyspatch draft
  slug: dyspatch-localize-draft
  url: https://artifacts.apis.io/dyspatch/skills/dyspatch-localize-draft.md
- name: Render a published Dyspatch template
  slug: dyspatch-render-published-template
  url: https://artifacts.apis.io/dyspatch/skills/dyspatch-render-published-template.md
slug: dyspatch
tags:
- Company
- Email
- Email Templates
- Marketing
- Messaging
- SMS
- Push Notifications
- Localization
- Content Management
- Developer Tools
website: https://www.dyspatch.io/
---
