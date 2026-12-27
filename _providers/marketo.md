---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://developers.marketo.com/'', ''status'': 301, ''note'': ''declared website redirects to https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/home — a different registrable domain (marketo.com -> adobe.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 202
  human_in_the_loop: 0
  name: Marketo Agentic Access
  operation_count: 367
  slug: marketo-agentic-access
  summary_line: 367 operations · 202 acting
api_count: 6
apis:
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Campaigns API from Marketo — 7 operation(s) for campaigns.
  name: Marketo Campaigns API
  phrasing_intents:
  - id: getCampaignsUsingGET
    intent: List campaigns
    question: Which campaigns exist in a program?
  - id: getCampaignByIdUsingGET
    intent: Get a campaign
    question: What are the details of one campaign?
  - id: scheduleCampaignUsingPOST
    intent: Schedule a batch campaign
    question: How do I run a batch campaign at a specific time?
  - id: triggerCampaignUsingPOST
    intent: Run a trigger campaign on leads
    question: How do I fire a trigger campaign on a list of leads?
  phrasing_ops: 4
  slug: marketo-campaigns-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Channel Controller
  name: Marketo Channels API
  phrasing_intents:
  - id: getChannelByNameUsingGET
    intent: Look up a channel by name
    question: How do I find a channel when I know its name?
  - id: getAllChannelsUsingGET
    intent: List all channels
    question: What channels exist in my Marketo instance?
  phrasing_ops: 2
  slug: marketo-channels-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Email Templates API from Marketo — 10 operation(s) for email templates.
  name: Marketo Email  Templates API
  phrasing_intents:
  - id: getTemplateByNameUsingGET
    intent: Get an email template by name
    question: How do I look up an email template when I know its name?
  - id: getTemplateByIdUsingGET
    intent: Get an email template by id
    question: Can I fetch an email template record using its id?
  - id: updateEmailTemplateUsingPOST
    intent: Update an email template's metadata
    question: How do I rename an email template or change its description?
  - id: approveDraftUsingPOST_1
    intent: Approve an email template's draft
    question: How do I approve the draft of an email template so it can be used?
  - id: cloneTemplateUsingPOST
    intent: Clone an email template
    question: How do I make a copy of an email template in a different folder?
  - id: getTemplateContentByIdUsingGET
    intent: Get an email template's content
    question: Can I fetch the actual HTML content of an email template?
  - id: updateEmailTemplateContentUsingPOST
    intent: Update an email template's content
    question: How do I change the HTML of an existing email template?
  - id: deleteTemplateUsingPOST
    intent: Delete an email template
    question: How do I permanently delete an email template?
  phrasing_ops: 13
  slug: marketo-email-templates-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Email Controller
  name: Marketo Emails API
  phrasing_intents:
  - id: getEmailByNameUsingGET
    intent: Look up an email by name
    question: How do I find an email by its name?
  - id: getEmailByIdUsingGET
    intent: Get an email by ID
    question: How do I fetch an email record by its ID?
  - id: updateEmailUsingPOST
    intent: Update an email's metadata
    question: Can I change an email's preheader or description?
  - id: approveDraftUsingPOST
    intent: Approve an email draft
    question: How do I approve the draft of an email so it can be sent?
  - id: cloneEmailUsingPOST
    intent: Clone an email
    question: How do I copy an existing email into a new one?
  - id: getEmailContentByIdUsingGET
    intent: Get an email's content
    question: How do I see the HTML content of an email?
  - id: updateEmailContentUsingPOST
    intent: Edit an email's send details
    question: Can I change who an email is sent from?
  - id: rearrangeModulesUsingPOST
    intent: Rearrange an email's modules
    question: How do I reorder the modules inside an email?
  phrasing_ops: 26
  slug: marketo-emails-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The File Contents API from Marketo — 1 operation(s) for file contents.
  name: Marketo File  Contents API
  phrasing_intents:
  - id: updateContentUsingPOST
    intent: Replace a file's content
    question: How do I upload new content into an existing file?
  phrasing_ops: 1
  slug: marketo-file-contents-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: File Controller
  name: Marketo Files API
  phrasing_intents:
  - id: getFileByNameUsingGET
    intent: Look up an asset file by name
    question: How do I find an asset file by its name?
  - id: getFileByIdUsingGET
    intent: Get an asset file by ID
    question: What does a file record look like when I fetch it by ID?
  - id: getFilesUsingGET
    intent: List files in a folder
    question: Which files are stored in a given folder?
  - id: createFileUsingPOST
    intent: Upload a file to a folder
    question: How do I upload a new file into a folder?
  phrasing_ops: 4
  slug: marketo-files-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Folder Controller
  name: Marketo Folders API
  phrasing_intents:
  - id: getFolderByNameUsingGET
    intent: Look up an asset folder by name
    question: How do I find an asset folder when I only know its name?
  - id: getFolderByIdUsingGET
    intent: Get an asset folder by id
    question: What are the details of an asset folder when I have its id?
  - id: updateFolderUsingPOST
    intent: Rename or archive an asset folder
    question: How do I rename an existing asset folder?
  - id: getFolderContentUsingGET
    intent: List the contents of an asset folder
    question: What assets are inside a given folder?
  - id: deleteFolderUsingPOST
    intent: Delete an asset folder
    question: How do I delete an empty asset folder?
  - id: getFolderUsingGET
    intent: List child folders of a root folder
    question: Which child folders sit under a given root folder?
  - id: createFolderUsingPOST
    intent: Create an asset folder
    question: How do I create a new folder under a parent folder?
  phrasing_ops: 7
  slug: marketo-folders-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Form Fields API from Marketo — 9 operation(s) for form fields.
  name: Marketo Form  Fields API
  phrasing_intents:
  - id: getAllFieldsUsingGET
    intent: List all form fields
    question: What fields can I put on a form?
  - id: getAllProgramMemberFieldsUsingGET
    intent: List program member form fields
    question: Which fields are available for program member forms?
  - id: addFormFieldVisibilityRuleUsingPOST
    intent: Show a form field conditionally
    question: How do I make a form field appear only when a condition is met?
  - id: updateFormFieldUsingPOST
    intent: Update a form field's settings
    question: How do I change the label or width of an existing form field?
  - id: deleteFormFieldUsingPOST
    intent: Remove a field from a form
    question: How do I delete a field from a form?
  - id: addFieldSetUsingPOST
    intent: Add a field set to a form
    question: How do I add a new field set to a Marketo form?
  - id: deleteFormFieldFromFieldSetUsingPOST
    intent: Remove a field from a fieldset
    question: How do I take a field out of a fieldset on a form?
  - id: getFormFieldByFormVidUsingGET
    intent: List the fields in a form
    question: What fields are on a particular form?
  phrasing_ops: 11
  slug: marketo-form-fields-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Form Controller
  name: Marketo Forms API
  phrasing_intents:
  - id: getLpFormByNameUsingGET
    intent: Look up a form by name
    question: How do I find a form when I only know its name?
  - id: getLpFormByIdUsingGET
    intent: Get a form by ID
    question: What does a specific form record contain, given its ID?
  - id: updateFormsUsingPOST
    intent: Update a form's metadata
    question: How do I change the font or theme of an existing form?
  - id: approveFromUsingPOST
    intent: Approve a form's draft
    question: What happens to the old approved version when I approve a form's draft?
  - id: cloneLpFormsUsingPOST
    intent: Clone a form
    question: How do I duplicate a form so I can edit the copy?
  - id: deleteFormByIdUsingPOST
    intent: Delete a form
    question: How do I delete a form I no longer use?
  - id: discardFormByIdUsingPOST
    intent: Discard a form's draft
    question: How do I throw away a form draft without approving it?
  - id: updateFormSubmitButtonUsingPOST
    intent: Update a form's submit button
    question: How do I change the text or style of a form's submit button?
  phrasing_ops: 13
  slug: marketo-forms-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Landing Page Content API from Marketo — 4 operation(s) for landing page content.
  name: Marketo Landing  Page  Content API
  phrasing_intents:
  - id: getLandingPageContentUsingGET
    intent: List the content sections of a landing page
    question: What content sections are on a landing page?
  - id: addLandingPageContentUsingPOST
    intent: Add a content section to a landing page
    question: How do I add a new section to a landing page?
  - id: updateLandingPageContentUsingPOST
    intent: Update a landing page content section
    question: How do I change the link URL of a section on a landing page?
  - id: removeLandingPageContentUsingPOST
    intent: Delete a landing page content section
    question: How do I remove a section from a landing page?
  - id: getLandingPageDynamicContentsUsingGET
    intent: Get a landing page dynamic content section
    question: What dynamic content is in a section of a landing page?
  - id: updateLandingPageDynamicContentUsingPOST
    intent: Update a landing page dynamic content section
    question: How do I change the segment a dynamic content section shows for?
  phrasing_ops: 6
  slug: marketo-landing-page-content-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Landing Page Redirect Rules API from Marketo — 4 operation(s) for landing page redirect rules.
  name: Marketo Landing  Page  Redirect  Rules API
  phrasing_intents:
  - id: getLandingPageRedirectRulesUsingGET
    intent: List landing page redirect rules
    question: Which landing page redirects are set up on my instance?
  - id: createLandingPageRedirectRuleUsingPOST
    intent: Create a landing page redirect rule
    question: How do I send visitors from one landing page to another?
  - id: getLandingPageRedirectRuleByIdUsingGET
    intent: Get a landing page redirect rule
    question: What does a specific landing page redirect rule look like?
  - id: updateLandingPageRedirectRuleUsingPOST
    intent: Update a landing page redirect rule
    question: Can I change the destination of an existing landing page redirect?
  - id: deleteLandingPageRedirectRuleUsingPOST
    intent: Delete a landing page redirect rule
    question: How do I remove an old redirect rule from a landing page?
  - id: getLandingPageDomainsUsingGET
    intent: List landing page domains and aliases
    question: Which domains and aliases are used for landing pages?
  phrasing_ops: 6
  slug: marketo-landing-page-redirect-rules-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Landing Page Templates API from Marketo — 9 operation(s) for landing page templates.
  name: Marketo Landing  Page  Templates API
  phrasing_intents:
  - id: getLandingPageTemplateByNameUsingGET
    intent: Look up a landing page template by name
    question: How do I find a landing page template when I only know its name?
  - id: getLandingPageTemplateByIdUsingGET
    intent: Get a landing page template by ID
    question: What does a particular landing page template record contain?
  - id: updateLpTemplateUsingPOST
    intent: Update a landing page template's metadata
    question: How do I rename a landing page template or change its description?
  - id: approveLandingPageTemplateUsingPOST
    intent: Approve a landing page template draft
    question: How do I publish a landing page template draft?
  - id: cloneLpTemplateUsingPOST
    intent: Clone a landing page template
    question: How do I copy a landing page template into a folder?
  - id: getLandingPageTemplateContentUsingGET
    intent: Get a landing page template's content
    question: How do I see the HTML content of a landing page template?
  - id: updateLandingPageTemplateContentUsingPOST
    intent: Replace a landing page template's content
    question: How do I overwrite the draft content of a landing page template?
  - id: deleteLpTemplateUsingPOST
    intent: Delete a landing page template
    question: How do I permanently remove a landing page template?
  phrasing_ops: 12
  slug: marketo-landing-page-templates-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Landing Pages API from Marketo — 11 operation(s) for landing pages.
  name: Marketo Landing  Pages API
  phrasing_intents:
  - id: getLandingPageByNameUsingGET
    intent: Look up a landing page by name
    question: How do I find a landing page when I only know its name?
  - id: getLandingPageByIdUsingGET
    intent: Get a landing page by ID
    question: What's the title and description of a landing page?
  - id: updateLandingPageUsingPOST
    intent: Update a landing page's metadata
    question: How do I change the title or description of a landing page?
  - id: approveLandingPageUsingPOST
    intent: Approve a landing page draft
    question: How do I publish a landing page draft?
  - id: cloneLandingPageUsingPOST
    intent: Clone a landing page
    question: Can I duplicate an existing landing page into a new folder?
  - id: deleteLandingPageByIdUsingPOST
    intent: Delete a landing page
    question: How do I permanently remove a landing page?
  - id: discardLandingPageByIdUsingPOST
    intent: Discard a landing page draft
    question: How do I throw away a landing page draft without approving it?
  - id: unapproveLandingPageByIdUsingPOST
    intent: Unapprove a landing page
    question: How do I revert an approved landing page back to a draft?
  phrasing_ops: 13
  slug: marketo-landing-pages-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Program Controller
  name: Marketo Programs API
  phrasing_intents:
  - id: getProgramByNameUsingGET
    intent: Look up a program by name
    question: How do I find a program when I only know its name?
  - id: getProgramListByTagUsingGET
    intent: Find programs tagged with a value
    question: Which programs carry a particular tag value?
  - id: getProgramByIdUsingGET
    intent: Get a program by its id
    question: How do I fetch one program when I have its id?
  - id: updateProgramUsingPOST
    intent: Update a program's metadata
    question: Can I change a program's name, dates or description?
  - id: getSmartListByProgramIdUsingGET
    intent: Get a program's smart list
    question: How do I get the smart list behind an email program?
  - id: approveProgramUsingPOST
    intent: Approve an unapproved email program
    question: How do I approve an email program that is still unapproved?
  - id: cloneProgramUsingPOST
    intent: Clone a program into a folder
    question: Can I make a copy of a program in a different folder?
  - id: deleteProgramUsingPOST
    intent: Delete a program
    question: How do I delete a program that is no longer used?
  phrasing_ops: 11
  slug: marketo-programs-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Segment Controller
  name: Marketo Segments API
  phrasing_intents:
  - id: getSegmentationUsingGET
    intent: List segmentations
    question: Which segmentations exist in my Marketo instance?
  - id: getSegmentsForSegmentationUsingGET
    intent: List segments in a segmentation
    question: What segments are inside a particular segmentation?
  phrasing_ops: 2
  slug: marketo-segments-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Smart Campaigns API from Marketo — 8 operation(s) for smart campaigns.
  name: Marketo Smart  Campaigns API
  phrasing_intents:
  - id: getSmartCampaignByIdUsingGET
    intent: Get a smart campaign by ID
    question: How do I look up a smart campaign when I know its ID?
  - id: updateSmartCampaignUsingPOST
    intent: Rename or redescribe a smart campaign
    question: Can I rename a smart campaign or change its description?
  - id: getSmartCampaignByNameUsingGET
    intent: Get a smart campaign by name
    question: How do I find a smart campaign by its name?
  - id: getSmartListBySmartCampaignIdUsingGET
    intent: Get the smart list inside a smart campaign
    question: Which smart list is a smart campaign built on?
  - id: getAllSmartCampaignsGET
    intent: List smart campaigns
    question: Which smart campaigns exist in Marketo?
  - id: createSmartCampaignUsingPOST
    intent: Create a smart campaign
    question: How do I create a new smart campaign?
  - id: activateSmartCampaignUsingPOST
    intent: Activate a trigger smart campaign
    question: How do I turn on a trigger smart campaign?
  - id: deactivateSmartCampaignUsingPOST
    intent: Deactivate a trigger smart campaign
    question: How do I pause a trigger smart campaign?
  phrasing_ops: 10
  slug: marketo-smart-campaigns-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Smart Lists API from Marketo — 4 operation(s) for smart lists.
  name: Marketo Smart  Lists API
  phrasing_intents:
  - id: getSmartListByIdUsingGET
    intent: Get a smart list by ID
    question: How do I fetch a smart list's rules by its ID?
  - id: getSmartListByNameUsingGET
    intent: Get a smart list by name
    question: Can I look up a smart list by its name?
  - id: deleteSmartListByIdUsingPOST
    intent: Delete a smart list
    question: How do I delete a smart list?
  - id: getSmartListsUsingGET
    intent: List smart lists
    question: Which smart lists have been created by users?
  - id: cloneSmartListUsingPOST
    intent: Clone a smart list
    question: How do I make a copy of a smart list?
  phrasing_ops: 5
  slug: marketo-smart-lists-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Snippet Controller
  name: Marketo Snippets API
  phrasing_intents:
  - id: getSnippetByIdUsingGET
    intent: Get a snippet by ID
    question: Can I fetch a snippet's metadata by its ID?
  - id: updateSnippetUsingPOST
    intent: Update a snippet's metadata
    question: Can I rename or archive an existing snippet?
  - id: approveSnippetUsingPOST
    intent: Approve a snippet's draft
    question: How do I approve a snippet draft so it can be used?
  - id: cloneSnippetUsingPOST
    intent: Clone a snippet
    question: Can I make a copy of a snippet in a different folder?
  - id: getSnippetContentByIdUsingGET
    intent: Get a snippet's content
    question: Can I read the actual HTML content of a snippet?
  - id: updateContentUsingPOST_1
    intent: Update a snippet's content
    question: How do I change the HTML inside a snippet?
  - id: deleteSnippetUsingPOST
    intent: Delete a snippet
    question: How do I delete a snippet that is still in use?
  - id: discardSnippetUsingPOST
    intent: Discard a snippet's draft
    question: Can I throw away a snippet draft without approving it?
  phrasing_ops: 13
  slug: marketo-snippets-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: The Static Lists API from Marketo — 3 operation(s) for static lists.
  name: Marketo Static  Lists API
  phrasing_intents:
  - id: getStaticListByIdUsingGET
    intent: Get a static list by ID
    question: How do I look up a static list's metadata when I know its ID?
  - id: updateStaticListUsingPOST
    intent: Update a static list's name or description
    question: Can I rename a static list or change its description?
  - id: getStaticListsUsingGET
    intent: List static lists in a folder
    question: Which static lists live in a particular folder?
  - id: createStaticListUsingPOST
    intent: Create a static list
    question: How do I create a static list of leads?
  - id: getStaticListByNameUsingGET
    intent: Look up a static list by name
    question: How do I find a static list when I only know its name?
  - id: deleteStaticListByIdUsingPOST
    intent: Delete a static list
    question: How do I delete a static list?
  - id: getLeadsByListIdUsingGET
    intent: List leads in a static list
    question: Which leads are members of a static list?
  - id: getListsUsingGET
    intent: Search static lists by name or program
    question: Can I find static lists by name across my workspace?
  phrasing_ops: 13
  slug: marketo-static-lists-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Token Controller
  name: Marketo Tokens API
  phrasing_intents:
  - id: getTokensByFolderIdUsingGET
    intent: List tokens in a folder
    question: Which My Tokens are available in a given folder?
  - id: addTokenTOFolderUsingPOST
    intent: Create or update a token
    question: How do I add a new token to a folder?
  - id: deleteTokenByNameUsingPOST
    intent: Delete a token by name
    question: How do I remove a token from a folder by its name?
  phrasing_ops: 3
  slug: marketo-tokens-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Activities Controller
  name: Marketo Activities API
  phrasing_intents:
  - id: getLeadActivitiesUsingGET
    intent: List lead activities
    question: Which activities have leads performed since a given date?
  - id: getDeletedLeadsUsingGET
    intent: List deleted leads
    question: Which leads were deleted after a certain date?
  - id: addCustomActivityUsingPOST
    intent: Add custom activities to leads
    question: How do I record a custom activity against a lead?
  - id: createCustomActivityTypeUsingPOST
    intent: Create a custom activity type
    question: How do I define a new custom activity type?
  - id: updateCustomActivityTypeUsingPOST
    intent: Update a custom activity type
    question: How do I change the description of an existing custom activity type?
  - id: approveCustomActivityTypeUsingPOST
    intent: Approve a custom activity type
    question: How do I publish a custom activity type draft?
  - id: createCustomActivityTypeAttributesUsingPOST
    intent: Add attributes to a custom activity type
    question: How do I add attributes to a custom activity type?
  - id: deleteCustomActivityTypeAttributesUsingPOST
    intent: Remove attributes from a custom activity type
    question: How do I remove attributes from a custom activity type?
  phrasing_ops: 16
  slug: marketo-activities-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Export Activities Controller
  name: Marketo Bulk Export Activities API
  phrasing_intents:
  - id: getExportActivitiesUsingGET
    intent: List recent activity export jobs
    question: Which activity export jobs did we create in the last week?
  - id: createExportActivitiesUsingPOST
    intent: Export activity data to a file
    question: How do I export lead activity data to a CSV file?
  - id: cancelExportActivitiesUsingPOST
    intent: Cancel an activity export job
    question: How do I cancel an activity export that's still queued?
  - id: enqueueExportActivitiesUsingPOST
    intent: Queue an activity export job
    question: How do I start processing an activity export I already created?
  - id: getExportActivitiesFileUsingGET
    intent: Download an activity export file
    question: How do I download the CSV file from a completed activity export?
  - id: getExportActivitiesStatusUsingGET
    intent: Check an activity export job's status
    question: Has my activity export finished yet?
  phrasing_ops: 6
  slug: marketo-bulk-export-activities-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Export Custom Objects Controller
  name: Marketo Bulk Export Custom Objects API
  phrasing_intents:
  - id: getExportCustomObjectsUsingGET
    intent: List custom object export jobs
    question: Which custom object export jobs were created in the last 7 days?
  - id: createExportCustomObjectsUsingPOST
    intent: Export a custom object to a file
    question: How do I export all records of a custom object to a CSV?
  - id: cancelExportCustomObjectsUsingPOST
    intent: Cancel a custom object export job
    question: Can I stop a custom object export that is still running?
  - id: enqueueExportCustomObjectsUsingPOST
    intent: Queue a custom object export job
    question: How do I start processing a custom object export I already created?
  - id: getExportCustomObjectsFileUsingGET
    intent: Download a custom object export file
    question: Where do I download the CSV file of a completed custom object export?
  - id: getExportCustomObjectsStatusUsingGET
    intent: Check a custom object export job's status
    question: Has my custom object export finished yet?
  phrasing_ops: 6
  slug: marketo-bulk-export-custom-objects-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Export Leads Controller
  name: Marketo Bulk Export Leads API
  phrasing_intents:
  - id: getExportLeadsUsingGET
    intent: List recent lead export jobs
    question: Which lead export jobs were created in the last 7 days?
  - id: createExportLeadsUsingPOST
    intent: Export leads matching a filter
    question: How do I export leads matching a filter?
  - id: cancelExportLeadsUsingPOST
    intent: Cancel a lead export job
    question: Can I cancel a lead export that's still queued?
  - id: enqueueExportLeadsUsingPOST
    intent: Queue a lead export job
    question: How do I start processing a lead export I've created?
  - id: getExportLeadsFileUsingGET
    intent: Download a lead export file
    question: Where do I download the CSV of a completed lead export?
  - id: getExportLeadsStatusUsingGET
    intent: Check a lead export job's status
    question: Has my lead export finished yet?
  phrasing_ops: 6
  slug: marketo-bulk-export-leads-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Export Program Members Controller
  name: Marketo Bulk Export Program Members API
  phrasing_intents:
  - id: getExportProgramMembersUsingGET
    intent: List program member export jobs
    question: Which program member export jobs have I created in the last week?
  - id: createExportProgramMembersUsingPOST
    intent: Export members of a program
    question: How do I export all members of a program?
  - id: cancelExportProgramMembersUsingPOST
    intent: Cancel a program member export
    question: Can I stop a program member export that is still running?
  - id: enqueueExportProgramMembersUsingPOST
    intent: Queue a program member export
    question: How do I start processing a program member export I created?
  - id: getExportProgramMembersFileUsingGET
    intent: Download a program member export file
    question: Where do I download the file from a completed program member export?
  - id: getExportProgramMembersStatusUsingGET
    intent: Check a program member export job
    question: Has my program member export finished yet?
  phrasing_ops: 6
  slug: marketo-bulk-export-program-members-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Import Custom Objects Controller
  name: Marketo Bulk Import Custom Objects API
  phrasing_intents:
  - id: importCustomObjectUsingPOST
    intent: Import records into a custom object
    question: How do I bulk import a CSV of custom object records?
  - id: getImportCustomObjectFailuresUsingGET
    intent: List failures of a custom object import
    question: Which records failed in my custom object import?
  - id: getImportCustomObjectStatusUsingGET
    intent: Check a custom object import's status
    question: Has my custom object import finished?
  - id: getImportCustomObjectWarningsUsingGET
    intent: List warnings of a custom object import
    question: Were there any warnings in my custom object import?
  phrasing_ops: 4
  slug: marketo-bulk-import-custom-objects-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Import Leads Controller
  name: Marketo Bulk Import Leads API
  phrasing_intents:
  - id: importLeadUsingPOST
    intent: Import a batch of leads
    question: How do I bulk import a CSV of new leads into Marketo?
  - id: getImportLeadStatusUsingGET
    intent: Check a bulk lead import batch
    question: Has my bulk lead import finished?
  - id: getImportLeadFailuresUsingGET
    intent: List failures from a lead import
    question: Which records failed in my lead import?
  - id: getImportLeadWarningsUsingGET
    intent: List warnings from a lead import
    question: Are there any warnings on my lead import?
  phrasing_ops: 4
  slug: marketo-bulk-import-leads-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Bulk Import Program Members Controller
  name: Marketo Bulk Import Program Members API
  phrasing_intents:
  - id: importProgramMemberUsingPOST
    intent: Import leads into a program
    question: How do I bulk add leads to a program?
  - id: getImportProgramMemberFailuresUsingGET
    intent: Get failed program member imports
    question: Which leads failed to import into a program?
  - id: getImportProgramMemberStatusUsingGET
    intent: Check a program member import
    question: Has my program member import finished?
  - id: getImportProgramMemberWarningsUsingGET
    intent: Get warnings from a program member import
    question: Were there warnings during my program member import?
  phrasing_ops: 4
  slug: marketo-bulk-import-program-members-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Sync company records (createOnly, updateOnly, or createOrUpdate)
  name: Marketo Companies API
  phrasing_intents:
  - id: syncCompanies
    intent: Sync company records to a subscription
    question: How do I upsert company records into a Marketo subscription?
  - id: getCompaniesUsingGET
    intent: Get companies by filter
    question: How do I pull company records that match a filter?
  - id: syncCompaniesUsingPOST
    intent: Insert, update or upsert companies
    question: How do I insert or update company records through the v1 endpoint?
  - id: deleteCompaniesUsingPOST
    intent: Delete company records
    question: How do I delete company records from Marketo?
  - id: describeUsingGET
    intent: Describe the company object
    question: What fields are available on the company object?
  - id: getCompanyFieldByNameUsingGET
    intent: Get a company field's metadata
    question: What type and length is a specific company field?
  - id: getCompanyFieldsUsingGET
    intent: List all company fields
    question: Which fields exist on company records?
  phrasing_ops: 7
  slug: marketo-companies-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Upsert (insert or update) custom object records
  name: Marketo Custom Objects API
  phrasing_intents:
  - id: syncCustomObjects
    intent: Upsert custom object records to a subscription
    question: How do I insert or update custom object records for a subscription?
  - id: listCustomObjectsUsingGET
    intent: List custom object types in the instance
    question: Which custom object types are available in my Marketo instance?
  - id: getCustomObjectsUsingGET
    intent: Find custom object records by filter
    question: How do I find custom object records that match a dedupe field value?
  - id: syncCustomObjectsUsingPOST
    intent: Insert, update or upsert custom object records
    question: How do I insert or update custom object records in a single call?
  - id: deleteCustomObjectsUsingPOST
    intent: Delete custom object records
    question: How do I delete custom object records by a dedupe field?
  - id: describeUsingGET_1
    intent: Describe a custom object type
    question: What fields and relationships does a custom object type have?
  - id: listCustomObjectTypesUsingGET
    intent: List custom object types with schema
    question: Which custom object types exist in my instance with their schema?
  - id: syncCustomObjectTypeUsingPOST
    intent: Create or update a custom object type
    question: How do I create a new custom object type?
  phrasing_ops: 18
  slug: marketo-custom-objects-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: API endpoints for managing email templates created with the new Email Designer in Marketo Engage.
  name: Marketo Email Templates (New) API
  phrasing_intents:
  - id: createContentUsingPOST_emailtemplate
    intent: Create an email template
    question: How do I create a new email template in Marketo?
  - id: cloneContentUsingPOST_emailtemplate
    intent: Clone an email template
    question: Can I copy an existing email template to reuse it?
  - id: filterContentUsingGET_emailtemplate
    intent: List email templates
    question: Which email templates exist in my workspace?
  - id: stateTransitionUsingPOST_emailtemplate
    intent: Approve or reject an email template
    question: How do I approve an email template for use?
  - id: getContentUsedByUsingPOST_emailtemplate
    intent: Find assets that use an email template
    question: Which campaigns or assets reference a given email template?
  - id: getContentUsingGET_emailtemplate
    intent: Get an email template
    question: How do I view the content of one email template?
  - id: deleteContentUsingPOST_emailtemplate
    intent: Delete an email template
    question: How do I delete an email template?
  - id: updateContentUsingPOST_emailtemplate
    intent: Update an email template
    question: Can I change the name or description of an existing email template?
  phrasing_ops: 11
  slug: marketo-email-templates-new-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: API endpoints for managing emails created with the new Email Designer in Marketo Engage.
  name: Marketo Emails (New) API
  phrasing_intents:
  - id: createContentUsingPOST_email
    intent: Create an email asset
    question: How do I create a new email asset in Marketo?
  - id: cloneContentUsingPOST_email
    intent: Clone an email asset
    question: Can I clone an existing email to start a new one?
  - id: filterContentUsingGET_email
    intent: List email assets
    question: Which emails are in a particular folder?
  - id: stateTransitionUsingPOST_email
    intent: Move an email to another state
    question: How do I approve or reject an email?
  - id: getContentUsedByUsingPOST_email
    intent: Find assets that reference an email
    question: Which campaigns or forms use a given email?
  - id: getContentUsingGET_email
    intent: Get an email asset
    question: How do I view the content of one email?
  - id: deleteContentUsingPOST_email
    intent: Delete an email asset
    question: How do I delete an email I no longer need?
  - id: updateContentUsingPOST_email
    intent: Update an email asset
    question: Can I change the subject line of an existing email?
  phrasing_ops: 11
  slug: marketo-emails-new-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: API endpoints for managing fragments created with the new Email Designer in Marketo Engage.
  name: Marketo Fragments (New) API
  phrasing_intents:
  - id: createContentUsingPOST_fragment
    intent: Create a snippet fragment
    question: How do I create a reusable snippet fragment in Marketo?
  - id: cloneContentUsingPOST_fragment
    intent: Clone a snippet fragment
    question: Can I duplicate an existing snippet fragment?
  - id: filterContentUsingGET_fragment
    intent: List snippet fragments
    question: Which snippet fragments are in a workspace?
  - id: stateTransitionUsingPOST_fragment
    intent: Move a snippet fragment to a new state
    question: How do I approve or reject a snippet fragment?
  - id: getContentUsedByUsingPOST_fragment
    intent: Find assets that reference a fragment
    question: Which assets use a particular snippet fragment?
  - id: getContentUsingGET_fragment
    intent: Get a snippet fragment
    question: What is the content of a snippet fragment?
  - id: deleteContentUsingPOST_fragment
    intent: Delete a snippet fragment
    question: How do I delete a snippet fragment?
  - id: updateContentUsingPOST_fragment
    intent: Update a snippet fragment
    question: Can I rename or edit an existing snippet fragment?
  phrasing_ops: 11
  slug: marketo-fragments-new-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Identity Controller
  name: Marketo Identity API
  phrasing_intents:
  - id: identityUsingGET
    intent: Get an access token via query
    question: How do I get an access token for Marketo using the query string?
  - id: identityUsingPOST
    intent: Get an access token via POST body
    question: Can I send the client ID and secret in a POST body instead of the query string?
  phrasing_ops: 2
  slug: marketo-identity-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Leads Controller
  name: Marketo Leads API
  phrasing_intents:
  - id: getLeadByIdUsingGET
    intent: Get a lead by Marketo ID
    question: Can I look up a single lead record by its Marketo ID?
  - id: getLeadsByFilterUsingGET
    intent: Find leads matching a field value
    question: How do I find leads whose email is on a list?
  - id: syncLeadUsingPOST
    intent: Upsert leads into Marketo
    question: How do I create or update leads in Marketo from a list?
  - id: deleteLeadsUsingPOST
    intent: Delete leads
    question: How do I delete leads from Marketo?
  - id: describeUsingGET_2
    intent: Describe lead fields (legacy)
    question: What does the older Describe Lead endpoint return about lead fields?
  - id: describeUsingGET_6
    intent: Describe searchable lead fields
    question: Which lead fields can I search on?
  - id: getLeadFieldByNameUsingGET
    intent: Get one lead field's metadata
    question: What are the settings of a single lead field?
  - id: updateLeadFieldUsingPOST
    intent: Update a lead field
    question: How do I change the label or type of an existing lead field?
  phrasing_ops: 22
  slug: marketo-leads-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Add leads to or remove leads from static lists
  name: Marketo Lists API
  phrasing_intents:
  - id: addToList
    intent: Add leads to a static list
    question: How do I add leads to a static list in Marketo?
  - id: removeFromList
    intent: Remove leads from a static list
    question: How do I remove leads from a static list?
  phrasing_ops: 2
  slug: marketo-lists-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Named Account Lists Controller
  name: Marketo Named Account Lists API
  phrasing_intents:
  - id: getNamedAccountListMembersUsingGET
    intent: List members of a named account list
    question: Which named accounts are in a particular named account list?
  - id: addNamedAccountListMembersUsingPOST
    intent: Add named accounts to a named account list
    question: How do I add named accounts to a named account list?
  - id: removeNamedAccountListMembersUsingPOST
    intent: Remove named accounts from a named account list
    question: How do I take named accounts out of a named account list?
  - id: getNamedAccountListsUsingGET
    intent: List named account lists
    question: What named account lists exist in Marketo?
  - id: syncNamedAccountListsUsingPOST
    intent: Create or update named account lists
    question: How do I create or update named account lists from a batch of records?
  - id: deleteNamedAccountListsUsingPOST
    intent: Delete named account lists
    question: How do I delete named account lists by dedupe fields?
  phrasing_ops: 6
  slug: marketo-named-account-lists-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Named Accounts Controller
  name: Marketo Named Accounts API
  phrasing_intents:
  - id: getNamedAccountFieldByNameUsingGET
    intent: Get one named account field
    question: What are the settings of a single named account field?
  - id: getNamedAccountFieldsUsingGET
    intent: List named account fields
    question: Which fields are available on named accounts?
  - id: getNamedAccountsUsingGET
    intent: Find named accounts
    question: How do I find named accounts that match a filter?
  - id: syncNamedAccountsUsingPOST
    intent: Insert, update or upsert named accounts
    question: How do I create or update named accounts in bulk?
  - id: deleteNamedAccountsUsingPOST
    intent: Delete named accounts
    question: How do I delete named accounts by a key?
  - id: describeUsingGET_3
    intent: Describe named accounts
    question: What fields does the named accounts object have?
  phrasing_ops: 6
  slug: marketo-named-accounts-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Opportunities Controller
  name: Marketo Opportunities API
  phrasing_intents:
  - id: getOpportunityFieldByNameUsingGET
    intent: Get one opportunity field definition
    question: What metadata is stored for a single opportunity field?
  - id: getOpportunityFieldsUsingGET
    intent: List opportunity fields
    question: Which fields exist on opportunity records?
  - id: getOpportunitiesUsingGET
    intent: List opportunities
    question: How do I find opportunities by account or owner?
  - id: syncOpportunitiesUsingPOST
    intent: Insert, update or upsert opportunities
    question: How do I load or update opportunity records?
  - id: deleteOpportunitiesUsingPOST
    intent: Delete opportunity records
    question: How do I delete opportunities by a field value?
  - id: describeUsingGET_4
    intent: Describe the opportunity object
    question: What fields does an opportunity record have?
  - id: getOpportunityRolesUsingGET
    intent: List opportunity roles
    question: Which roles are attached to a given opportunity?
  - id: syncOpportunityRolesUsingPOST
    intent: Insert, update or upsert opportunity roles
    question: How do I load or update opportunity roles?
  phrasing_ops: 10
  slug: marketo-opportunities-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Upsert (insert or update) person/lead records
  name: Marketo Persons API
  phrasing_intents:
  - id: syncPersons
    intent: Upsert a batch of person records
    question: How do I insert or update a batch of leads in Marketo?
  phrasing_ops: 1
  slug: marketo-persons-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Sync program member status or delete (remove) members from programs
  name: Marketo Program Members API
  phrasing_intents:
  - id: syncProgramMembers
    intent: Add or update leads in programs
    question: How do I add leads to a program or update their program status?
  - id: deleteProgramMembers
    intent: Remove leads from programs
    question: How do I remove leads from a program without deleting the leads?
  - id: getProgramMemberFieldByNameUsingGET
    intent: Get one program member field
    question: What are the settings of a single program member field?
  - id: updateProgramMemberFieldUsingPOST
    intent: Update a program member field
    question: How do I rename or change the type of a program member field?
  - id: getProgramMemberFieldsUsingGET
    intent: List program member fields
    question: Which fields can I use to filter program members?
  - id: createProgramMemberFieldUsingPOST
    intent: Create program member fields
    question: How do I add a new field to program members?
  - id: syncProgramMemberStatusUsingPOST
    intent: Change program member status for leads
    question: How do I move a list of leads into a program status?
  - id: getProgramMembersUsingGET
    intent: List leads in a program
    question: Which leads are in a particular program?
  phrasing_ops: 11
  slug: marketo-program-members-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Tag Controller
  name: Marketo Tags API
  phrasing_intents:
  - id: getTagByNameUsingGET
    intent: Look up a tag type by name
    question: What values can a given tag type take?
  - id: getTagTypesUsingGET
    intent: List tag types
    question: Which tag types are available for tagging assets?
  phrasing_ops: 2
  slug: marketo-tags-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Stats Controller
  name: Marketo Usage API
  phrasing_intents:
  - id: getDailyErrorsUsingGET
    intent: Count today's API errors
    question: How many API errors has Marketo had today?
  - id: getLast7DaysErrorsUsingGET
    intent: Count API errors over the last 7 days
    question: How have my API errors trended over the last week?
  - id: getDailyUsageUsingGET
    intent: Get today's API call usage
    question: How many API calls have I used today?
  - id: getLast7DaysUsageUsingGET
    intent: Get API call usage over the last 7 days
    question: How many API calls have I used in the past week?
  phrasing_ops: 4
  slug: marketo-usage-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Marketo Engage provides a set of User Management endpoints allow you to perform CRUD operations on user records in Marketo.
  name: Marketo User Management API
  phrasing_intents:
  - id: getUsersUsingGET
    intent: List all users
    question: Who are all the users in our Marketo instance?
  - id: inviteUserUsingPOST
    intent: Invite a new user
    question: How do I invite a new person to Marketo?
  - id: getRolesUsingGET
    intent: List user roles
    question: What roles can I assign to users?
  - id: getWorkspacesUsingGET
    intent: List workspaces
    question: Which workspaces exist in our instance?
  - id: deleteUserUsingPOST
    intent: Delete a user
    question: How do I remove an existing user?
  - id: deleteInvitedUserUsingPOST
    intent: Delete a pending user invitation
    question: How do I cancel an invitation that hasn't been accepted?
  - id: updateUserAttributeUsingPOST
    intent: Update a user's attributes
    question: How do I change an existing user's name or email?
  - id: getUserRolesAndWorkspacesUsingGET
    intent: Get a user's roles and workspaces
    question: Which roles and workspaces does a given user have?
  phrasing_ops: 12
  slug: marketo-user-management-api
- baseURL: https://{munchkinId}.mktorest.com/rest
  baseurl_source: declared
  description: Sales Persons Controller
  name: Marketo Salespersons API
  phrasing_intents:
  - id: getSalesPersonUsingGET
    intent: Find salespersons by a field
    question: How do I find the salesperson record for a given account?
  - id: syncSalesPersonsUsingPOST
    intent: Insert, update or upsert salespersons
    question: How do I add new salespeople to Marketo?
  - id: deleteSalesPersonUsingPOST
    intent: Delete salesperson records
    question: How do I remove salespeople from Marketo?
  - id: describeUsingGET_5
    intent: Describe the salesperson object
    question: What fields does the salesperson object have?
  phrasing_ops: 4
  slug: marketo-salespersons-api
artifact_total: 126
asyncapis:
- description: 'AsyncAPI 2.6 description of the two event-shaped surfaces Marketo Engage (Adobe) exposes to integrators: 1. Outbound Webhooks fired from Smart Campaign "Call Webhook" flow steps. Marketo issues an HTT'
  name: Marketo Engage Events
  slug: marketo-events-asyncapi
collections:
- collection_type: open
  name: Marketo Engage Rest Approve API
  slug: open-marketo-approve-api
- collection_type: open
  name: Marketo Engage Rest Approve Assets API
  slug: open-marketo-assets-api
- collection_type: open
  name: Marketo Engage Rest Approve Campaigns API
  slug: open-marketo-campaigns-api
- collection_type: open
  name: Marketo Engage Rest Approve Cc API
  slug: open-marketo-cc-api
- collection_type: open
  name: Marketo Engage Rest Approve Channel API
  slug: open-marketo-channel-api
- collection_type: open
  name: Marketo Engage Rest Approve Channels API
  slug: open-marketo-channels-api
- collection_type: open
  name: Marketo Engage Rest Approve Clone.json API
  slug: open-marketo-clone-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Content API
  slug: open-marketo-content-api
- collection_type: open
  name: Marketo Engage Rest Approve Content.json API
  slug: open-marketo-content-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Delete.json API
  slug: open-marketo-delete-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Discard API
  slug: open-marketo-discard-api
- collection_type: open
  name: Marketo Engage Rest Approve Dynamic API
  slug: open-marketo-dynamic-api
- collection_type: open
  name: Marketo Engage Rest Approve Email API
  slug: open-marketo-email-api
- collection_type: open
  name: Marketo Engage Rest Approve Email  Templates API
  slug: open-marketo-email-templates-api
- collection_type: open
  name: Marketo Engage Rest Approve Emails API
  slug: open-marketo-emails-api
- collection_type: open
  name: Marketo Engage Rest API
  slug: open-marketo-engage-rest-api
- collection_type: open
  name: Marketo Engage Rest Approve Field API
  slug: open-marketo-field-api
- collection_type: open
  name: Marketo Engage Rest Approve Fields API
  slug: open-marketo-fields-api
- collection_type: open
  name: Marketo Engage Rest Approve File API
  slug: open-marketo-file-api
- collection_type: open
  name: Marketo Engage Rest Approve File  Contents API
  slug: open-marketo-file-contents-api
- collection_type: open
  name: Marketo Engage Rest Approve Files API
  slug: open-marketo-files-api
- collection_type: open
  name: Marketo Engage Rest Approve Folder API
  slug: open-marketo-folder-api
- collection_type: open
  name: Marketo Engage Rest Approve Folders API
  slug: open-marketo-folders-api
- collection_type: open
  name: Marketo Engage Rest Approve Form API
  slug: open-marketo-form-api
- collection_type: open
  name: Marketo Engage Rest Approve Form  Fields API
  slug: open-marketo-form-fields-api
- collection_type: open
  name: Marketo Engage Rest Approve Forms API
  slug: open-marketo-forms-api
- collection_type: open
  name: Marketo Engage Rest Approve Full API
  slug: open-marketo-full-api
- collection_type: open
  name: Marketo Engage Rest Approve Id API
  slug: open-marketo-id-api
- collection_type: open
  name: Marketo Engage Rest Approve .Json API
  slug: open-marketo-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Landing API
  slug: open-marketo-landing-api
- collection_type: open
  name: Marketo Engage Rest Approve Landing  Page  Content API
  slug: open-marketo-landing-page-content-api
- collection_type: open
  name: Marketo Engage Rest Approve Landing  Page  Redirect  Rules API
  slug: open-marketo-landing-page-redirect-rules-api
- collection_type: open
  name: Marketo Engage Rest Approve Landing  Page  Templates API
  slug: open-marketo-landing-page-templates-api
- collection_type: open
  name: Marketo Engage Rest Approve Landing  Pages API
  slug: open-marketo-landing-pages-api
- collection_type: open
  name: Marketo Engage Rest Approve Member API
  slug: open-marketo-member-api
- collection_type: open
  name: Marketo Engage Rest Approve Modules API
  slug: open-marketo-modules-api
- collection_type: open
  name: Marketo Engage Rest Approve Name API
  slug: open-marketo-name-api
- collection_type: open
  name: Marketo Engage Rest Approve Name.json API
  slug: open-marketo-name-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Page API
  slug: open-marketo-page-api
- collection_type: open
  name: Marketo Engage Rest Approve Program API
  slug: open-marketo-program-api
- collection_type: open
  name: Marketo Engage Rest Approve Programs API
  slug: open-marketo-programs-api
- collection_type: open
  name: Marketo Engage Rest Approve Redirect API
  slug: open-marketo-redirect-api
- collection_type: open
  name: Marketo Engage Approve Rest API
  slug: open-marketo-rest-api
- collection_type: open
  name: Marketo Engage Rest Approve Rules API
  slug: open-marketo-rules-api
- collection_type: open
  name: Marketo Engage Rest Approve Segments API
  slug: open-marketo-segments-api
- collection_type: open
  name: Marketo Engage Rest Approve Segments.json API
  slug: open-marketo-segments-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Send API
  slug: open-marketo-send-api
- collection_type: open
  name: Marketo Engage Rest Approve Set API
  slug: open-marketo-set-api
- collection_type: open
  name: Marketo Engage Rest Approve Smart API
  slug: open-marketo-smart-api
- collection_type: open
  name: Marketo Engage Rest Approve Smart  Campaigns API
  slug: open-marketo-smart-campaigns-api
- collection_type: open
  name: Marketo Engage Rest Approve Smart  Lists API
  slug: open-marketo-smart-lists-api
- collection_type: open
  name: Marketo Engage Rest Approve Snippets API
  slug: open-marketo-snippets-api
- collection_type: open
  name: Marketo Engage Rest Approve Static API
  slug: open-marketo-static-api
- collection_type: open
  name: Marketo Engage Rest Approve Static  Lists API
  slug: open-marketo-static-lists-api
- collection_type: open
  name: Marketo Engage Rest Approve Submit API
  slug: open-marketo-submit-api
- collection_type: open
  name: Marketo Engage Rest Approve Template API
  slug: open-marketo-template-api
- collection_type: open
  name: Marketo Engage Rest Approve Templates API
  slug: open-marketo-templates-api
- collection_type: open
  name: Marketo Engage Rest Approve Text.json API
  slug: open-marketo-text-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Thank API
  slug: open-marketo-thank-api
- collection_type: open
  name: Marketo Engage Rest Approve Tokens API
  slug: open-marketo-tokens-api
- collection_type: open
  name: Marketo Engage Rest Approve Type API
  slug: open-marketo-type-api
- collection_type: open
  name: Marketo Engage Rest Approve Unapprove.json API
  slug: open-marketo-unapprove-json-api
- collection_type: open
  name: Marketo Engage Rest Approve Used API
  slug: open-marketo-used-api
- collection_type: open
  name: Marketo Engage Rest Approve Variable API
  slug: open-marketo-variable-api
- collection_type: open
  name: Marketo Engage Rest Approve Variables API
  slug: open-marketo-variables-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.adobe.com/
- group: other
  href: https://artifacts.apis.io/marketo/capabilities/marketo-capability-edges.yml
  title: Marketo Business Capability Map
  type: CapabilityMap
  url: capabilities/marketo-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/marketo/overlays/marketo-asset-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketo-asset-overlay.yaml
- group: other
  href: https://artifacts.apis.io/marketo/overlays/marketo-lead-database-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketo-lead-database-overlay.yaml
- group: other
  href: https://artifacts.apis.io/marketo/overlays/marketo-user-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketo-user-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/marketo/overlays/marketo-identity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketo-identity-overlay.yaml
- group: other
  href: https://artifacts.apis.io/marketo/overlays/marketo-data-ingestion-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/marketo-data-ingestion-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/marketo/agentic-access/marketo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marketo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marketo/security/marketo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketo-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adobemarketoengage
- group: start
  title: ''
  type: DeveloperPortal
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/home
- group: start
  title: ''
  type: Portal
  url: https://developers.marketo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/rest/rest-api
- group: docs
  title: ''
  type: APIReference
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/rest/endpoint-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/getting-started
- group: operate
  title: ''
  type: Support
  url: https://experienceleaguecommunities.adobe.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Marketo
- group: design
  title: ''
  type: Webhooks
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/webhooks/webhooks
- group: build
  title: ''
  type: Libraries
  url: https://github.com/Marketo/Community-Supported-Client-Libraries
- group: build
  href: https://artifacts.apis.io/marketo/packages/marketo-packages.yml
  title: ''
  type: Packages
  url: packages/marketo-packages.yml
- group: build
  href: https://artifacts.apis.io/marketo/packages/marketo-packages.yml
  title: First-party Marketo SDKs (Mobile Engagement iOS/Android) and the community client-library index
  type: SDKs
  url: packages/marketo-packages.yml
- group: auth
  href: https://artifacts.apis.io/marketo/authentication/marketo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/marketo/scopes/marketo-scopes.yml
  title: Access API role permissions (Marketo has no OAuth scope vocabulary)
  type: OAuthScopes
  url: scopes/marketo-scopes.yml
- group: design
  href: https://artifacts.apis.io/marketo/errors/marketo-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketo-error-codes.yml
- group: design
  href: https://artifacts.apis.io/marketo/conventions/marketo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marketo-conventions.yml
- group: operate
  href: https://artifacts.apis.io/marketo/rate-limits/marketo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marketo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marketo/plans/marketo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marketo-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/marketo/finops/marketo-finops.yml
  title: ''
  type: FinOps
  url: finops/marketo-finops.yml
- group: design
  href: https://artifacts.apis.io/marketo/lifecycle/marketo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/marketo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.adobe.com/
- group: operate
  title: Dated breaking-change announcements (access_token parameter removal 2026-08-31, SOAP retired 2026-07-31)
  type: Deprecation
  url: https://experienceleague.adobe.com/en/docs/marketo/using/release-notes/current
- group: operate
  href: https://artifacts.apis.io/marketo/changelog/marketo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/marketo-changelog.yml
- group: design
  href: https://artifacts.apis.io/marketo/conformance/marketo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketo-conformance.yml
- group: design
  href: https://artifacts.apis.io/marketo/data-model/marketo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketo-data-model.yml
- group: design
  href: https://artifacts.apis.io/marketo/components/marketo-components.yml
  title: ''
  type: Components
  url: components/marketo-components.yml
- group: agent
  href: https://artifacts.apis.io/marketo/mcp/marketo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/marketo-mcp.yml
- group: build
  href: https://artifacts.apis.io/marketo/mcp/marketo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/marketo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/marketo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/marketo/llms/marketo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketo-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketo/well-known/marketo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/marketo/well-known/marketo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/marketo-security.txt
- group: auth
  href: https://artifacts.apis.io/marketo/security/marketo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marketo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marketo/security/marketo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marketo-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/marketo/rules/marketo-asyncapi-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/marketo-asyncapi-spectral-rules.yml
- group: operate
  title: ''
  type: Contact
  url: https://experienceleaguecommunities.adobe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adobe.com/legal.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adobe.com/privacy/policy.html
- group: commercial
  title: ''
  type: License
  url: https://experienceleague.adobe.com/en/docs/marketo-developer/marketo/api-license
- group: commercial
  href: https://artifacts.apis.io/marketo/terms/marketo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marketo-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/marketo/data-license/marketo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marketo-data-license.yml
created: '2023-11-23'
description: Marketo, an Adobe company, develops and sells B2B marketing automation software for account-based marketing, lead management, email marketing and campaign execution. Adobe Marketo Engage publishes five machine-readable specifications covering 367 REST operations across five surfaces — a Lead Database API for person records, activity and change feeds, companies, opportunities, custom objects, static lists, smart campaigns and bulk import/export; an Asset API for emails, landing pages, forms, templates, snippets and segments; a User Management API for users, roles and workspaces; an Identity endpoint issuing two-legged OAuth 2.0 client-credentials tokens; and an asynchronous Data Ingestion API on a separate Adobe-hosted domain. The base URL is per-subscription (https://{munchkinId}.mktorest.com), authorization is role-permission rather than OAuth-scope based, and most failures — including rate-limit and quota exhaustion — are returned inside an HTTP 200 body.
finops:
- has_sources: true
  method: derived
  name: Marketo Finops
  primary_unit: ''
  service_category: ''
  slug: marketo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marketo.png
layout: provider
modified: '2026-08-13'
name: Marketo
nav: Providers
network: true
overview: 'Marketo publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Campaigns API, Channels API, Email  Templates API, and 42 more. Tagged areas include Adobe, Automation, Marketing, Marketing Automation, and Email Marketing.


  The Marketo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Marketo''s developer surface includes developer portal, documentation, API reference, getting-started guide, support, authentication, changelog, and 43 more developer resources.'
plans:
- name: Marketo Plans Pricing
  plan_count: 0
  slug: marketo-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 6
  name: Marketo Rate Limits
  slug: marketo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Marketo — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: marketo-asyncapi-spectral-rules
scopes:
- name: Marketo Scopes
  scope_count: 24
  slug: marketo-scopes
  summary_line: 24 scopes
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.83
  coverage:
    artifact_dirs: 38
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 49.7
    developer_ergonomics: 62.2
    discoverability: 89.3
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 45
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/marketo/marketo-2026-06-20T184954.png
security:
- kind: authentication
  name: Marketo Authentication
  slug: marketo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Marketo Domain Security
  slug: marketo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Marketo Vulnerability Disclosure
  slug: marketo-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 6
skills:
- name: Authenticate against a Marketo instance
  slug: marketo-authenticate
  url: https://artifacts.apis.io/marketo/skills/marketo-authenticate.md
- name: Run a bulk lead export job
  slug: marketo-bulk-export-leads
  url: https://artifacts.apis.io/marketo/skills/marketo-bulk-export-leads.md
- name: Read the activity and change feeds
  slug: marketo-read-activity-feed
  url: https://artifacts.apis.io/marketo/skills/marketo-read-activity-feed.md
- name: Add people to a list and trigger a campaign
  slug: marketo-trigger-campaign
  url: https://artifacts.apis.io/marketo/skills/marketo-trigger-campaign.md
- name: Upsert people safely
  slug: marketo-upsert-people
  url: https://artifacts.apis.io/marketo/skills/marketo-upsert-people.md
- name: Stay inside the API budget
  slug: marketo-watch-the-quota
  url: https://artifacts.apis.io/marketo/skills/marketo-watch-the-quota.md
slug: marketo
tags:
- Adobe
- Automation
- Marketing
- Marketing Automation
- Email Marketing
- Lead Management
- Campaign Management
- CRM
- Customer Engagement
- B2B
- Marketo
website: https://www.adobe.com/
---
