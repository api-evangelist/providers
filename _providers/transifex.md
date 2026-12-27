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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 57
  human_in_the_loop: 0
  name: Transifex Agentic Access
  operation_count: 113
  slug: transifex-agentic-access
  summary_line: 113 operations · 57 acting
api_count: 1
apis:
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Activity Reports API from Transifex — 9 operation(s) for activity reports.
  name: Transifex Activity Reports API
  phrasing_intents:
  - id: postOrganizationActivityReportsAsyncDownloads
    intent: Request an organization activity report download
    question: How do I get a CSV of every translation activity across my organization?
  - id: getOrganizationActivityReportsAsyncDownloadsByOrganizationActivityReportsAsyncDownloadId
    intent: Check an organization activity report download
    question: Has my organization activity report finished compiling?
  - id: postProjectActivityReportsAsyncDownloads
    intent: Request a project activity report
    question: How do I export a project's activity as a report?
  - id: getProjectActivityReportsAsyncDownloadsByProjectActivityReportsAsyncDownloadId
    intent: Check a project activity report download
    question: Has my project activity report finished compiling?
  - id: getProjectLocalizationActivity
    intent: Get translated word counts for a project
    question: How many words were translated, reviewed and proofread in a project?
  - id: postResourceActivityReportsAsyncDownloads
    intent: Request a resource activity report
    question: How do I get a report of activity for one resource?
  - id: getResourceActivityReportsAsyncDownloadsByResourceActivityReportsAsyncDownloadId
    intent: Check a resource activity report download
    question: Has my resource activity report finished compiling?
  - id: postTeamActivityReportsAsyncDownloads
    intent: Request a team activity report
    question: How do I export team activity across a project?
  phrasing_ops: 9
  slug: transifex-activity-reports-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Context Screenshots API from Transifex — 5 operation(s) for context screenshots.
  name: Transifex Context Screenshots API
  phrasing_intents:
  - id: getContextScreenshotMaps
    intent: List context screenshot maps for a resource
    question: Which context screenshot maps exist for a resource string?
  - id: postContextScreenshotMaps
    intent: Upload a context screenshot map
    question: How do I attach a screenshot map to a resource string?
  - id: deleteContextScreenshotMapsByContextScreenshotMapId
    intent: Delete a context screenshot map
    question: Can I delete a context screenshot map?
  - id: getContextScreenshotMapsByContextScreenshotMapId
    intent: Get a context screenshot map
    question: What are the details of one context screenshot map?
  - id: getContextScreenshots
    intent: List context screenshots in a project
    question: What context screenshots exist in a project?
  - id: deleteContextScreenshotsByContextScreenshotId
    intent: Delete a context screenshot
    question: How do I remove a screenshot from a translation context?
  - id: getContextScreenshotsByContextScreenshotId
    intent: Get a context screenshot
    question: How do I look up one screenshot attached to a translation context?
  - id: patchContextScreenshotsByContextScreenshotId
    intent: Update a context screenshot
    question: Can I rename or edit an existing context screenshot?
  phrasing_ops: 9
  slug: transifex-context-screenshots-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Glossaries
  name: Transifex Glossaries API
  phrasing_intents:
  - id: getGlossaries
    intent: List glossaries
    question: Which glossaries exist in my organization?
  - id: getGlossariesByGlossaryId
    intent: Get a glossary
    question: What languages and terms does a glossary contain?
  - id: postGlossariesAsyncDownloads
    intent: Download a glossary as CSV
    question: How do I export a glossary to a CSV file?
  - id: getGlossariesAsyncDownloadsByGlossariesAsyncDownloadId
    intent: Check a glossary download job
    question: Has my glossary CSV download finished?
  phrasing_ops: 4
  slug: transifex-glossaries-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Internationalization formats supported by Transifex.
  name: Transifex I18n Formats API
  phrasing_intents:
  - id: getI18nFormats
    intent: List supported i18n file formats
    question: Which file formats does Transifex support for internationalization?
  phrasing_ops: 1
  slug: transifex-i18n-formats-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Languages objects represent each available language in Transifex.
  name: Transifex Languages API
  phrasing_intents:
  - id: getLanguages
    intent: List supported languages
    question: Which languages does Transifex support?
  - id: getLanguagesByLanguageId
    intent: Get a supported language
    question: What are the details of a specific supported language?
  phrasing_ops: 2
  slug: transifex-languages-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Represents Transifex's organizations. Every user can be a member of one or multiple organizations. Only the organizations the authenticated user belongs to will appear here.
  name: Transifex Organizations API
  phrasing_intents:
  - id: getOrganizations
    intent: List organizations I belong to
    question: Which Transifex organizations does my user account belong to?
  - id: getOrganizationsByOrganizationId
    intent: Get an organization's details
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: transifex-organizations-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Project Webhooks lets you specify actions which will trigger some notification event. When that event occurs, Transfex application will make a HTTP request to the URL configured for the webhook (callb
  name: Transifex Project Webhooks API
  phrasing_intents:
  - id: getProjectWebhooks
    intent: List a project's webhooks
    question: Which webhooks are configured for a project?
  - id: postProjectWebhooks
    intent: Create a project webhook
    question: How do I get notified when a project's resources change?
  - id: deleteProjectWebhooksByWebhookId
    intent: Delete a project webhook
    question: How do I stop a project webhook from firing?
  - id: getProjectWebhooksByWebhookId
    intent: Get a project webhook
    question: What URL and events does a project webhook use?
  - id: patchProjectWebhooksByWebhookId
    intent: Update a project webhook
    question: Can I pause a project webhook without deleting it?
  phrasing_ops: 5
  slug: transifex-project-webhooks-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Represents projects, as used within Transifex. Each project belongs to an organization.
  name: Transifex Projects API
  phrasing_intents:
  - id: getProjects
    intent: List projects in an organization
    question: Which projects belong to my organization?
  - id: postProjects
    intent: Create a project
    question: How do I create a new project?
  - id: deleteProjectsByProjectId
    intent: Delete a project
    question: How do I delete a project?
  - id: getProjectsByProjectId
    intent: Get a project's details
    question: What are the details of a specific project?
  - id: patchProjectsByProjectId
    intent: Update a project
    question: How do I rename or edit a project?
  - id: getProjectsByProjectIdLanguages
    intent: List a project's target languages
    question: Which languages is a project set up to translate into?
  - id: getProjectsByProjectIdMaintainers
    intent: List a project's maintainers
    question: Who are the maintainers of a project?
  - id: deleteProjectsByProjectIdRelationshipsLanguages
    intent: Remove a language from a project
    question: How do I stop a project from translating into a language?
  phrasing_ops: 17
  slug: transifex-projects-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Represents comments on resource strings. These are the same comments exposed in the Transifex Editor under the "Comments" tab. A comment can also be flagged as an **issue**. In this case, some extra f
  name: Transifex Resource String Comments API
  phrasing_intents:
  - id: getResourceStringComments
    intent: List comments on resource strings
    question: What comments have been left on localization strings in my projects?
  - id: postResourceStringComments
    intent: Comment on a resource string
    question: How do I leave a comment on a string in a localization file?
  - id: deleteResourceStringCommentsByCommentId
    intent: Delete a resource string comment
    question: How do I remove a comment from a string?
  - id: getResourceStringCommentsByCommentId
    intent: Get a resource string comment
    question: What does a specific comment on a string say?
  - id: patchResourceStringCommentsByCommentId
    intent: Update a resource string comment
    question: Can I change the status of a comment on a string?
  phrasing_ops: 5
  slug: transifex-resource-string-comments-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Resource Strings
  name: Transifex Resource Strings API
  phrasing_intents:
  - id: deleteResourceStrings
    intent: Bulk delete source strings from a file-less resource
    question: Can I delete several source strings from a file-less resource at once?
  - id: getResourceStrings
    intent: List source strings in a resource
    question: How do I list the source strings in a file-less resource?
  - id: patchResourceStrings
    intent: Bulk update source strings in a file-less resource
    question: How do I update many source strings in a file-less resource at once?
  - id: postResourceStrings
    intent: Create a source string in a file-less resource
    question: How do I add a new source string to a file-less resource?
  - id: deleteResourceStringsByResourceStringId
    intent: Delete a source string
    question: How do I delete one source string from a file-less resource?
  - id: getResourceStringsByResourceStringId
    intent: Get a source string
    question: What are the details of one source string?
  - id: patchResourceStringsByResourceStringId
    intent: Update a source string
    question: How do I edit one source string?
  - id: postResourceStringsAsyncDownloads
    intent: Start a source file download job
    question: How do I download the source file for a resource?
  phrasing_ops: 12
  slug: transifex-resource-strings-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Resource Translations API from Transifex — 7 operation(s) for resource translations.
  name: Transifex Resource Translations API
  phrasing_intents:
  - id: getResourceTranslations
    intent: List translations for a resource and language
    question: Which translations exist for a resource in a given language?
  - id: patchResourceTranslations
    intent: Bulk update many translations at once
    question: Can I update several resource translations in one request?
  - id: getResourceTranslationsByResourceTranslationId
    intent: Get one translation
    question: What content and status does a single translation have?
  - id: patchResourceTranslationsByResourceTranslationId
    intent: Update one translation
    question: Can I review or proofread a single translation?
  - id: postResourceTranslationsAsyncDownloads
    intent: Download a resource's translations as a file
    question: How do I download all of a resource's translated strings as a file?
  - id: getResourceTranslationsAsyncDownloadsByResourceTranslationsAsyncDownloadId
    intent: Check a translation download job
    question: Has my translation file download finished?
  - id: postResourceTranslationsAsyncFillups
    intent: Trigger a fillup of a resource's translations
    question: How do I trigger a fillup of a resource's translations?
  - id: postResourceTranslationsAsyncUploads
    intent: Upload a translation file for a language
    question: How do I upload a translation file for a specific language?
  phrasing_ops: 9
  slug: transifex-resource-translations-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Represents a resource that holds source strings. Resources belong to a specific project in Transifex.
  name: Transifex Resources API
  phrasing_intents:
  - id: postResourceAsyncMerges
    intent: Merge a git branch into a resource
    question: How do I merge a git branch into a resource?
  - id: getResourceAsyncMerges{resourceAsyncMergeId}
    intent: Check a resource merge job
    question: Has my resource merge finished?
  - id: getResources
    intent: List resources in a project
    question: Which resources exist in a project?
  - id: postResources
    intent: Create a resource without content
    question: How do I create a resource without uploading content?
  - id: deleteResourcesByResourceId
    intent: Delete a resource
    question: How do I delete a resource?
  - id: getResourcesByResourceId
    intent: Get a resource's details
    question: What are the details of a resource?
  - id: patchResourcesByResourceId
    intent: Update a resource
    question: How do I rename or change a resource?
  phrasing_ops: 7
  slug: transifex-resources-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Statistics API from Transifex — 2 operation(s) for statistics.
  name: Transifex Statistics API
  phrasing_intents:
  - id: getResourceLanguageStats
    intent: Get translation progress for a project
    question: How far along are translations in a project across all languages?
  - id: getResourceLanguageStatsByResourceLanguageStatsId
    intent: Get stats for one language on a resource
    question: How much of a specific language's translation is complete?
  phrasing_ops: 2
  slug: transifex-statistics-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Tasks are work items that can be assigned to users within a project. They help organize and track translation work.
  name: Transifex Tasks API
  phrasing_intents:
  - id: getTasks
    intent: List translation tasks in an organization
    question: Which translation tasks exist in my organization?
  - id: postTasks
    intent: Create a translation task
    question: How do I create a new translation task for a project?
  - id: deleteTasksByTaskId
    intent: Delete a translation task
    question: How do I delete a translation task?
  - id: getTasksByTaskId
    intent: Get a translation task
    question: What are the details of one translation task?
  - id: patchTasksByTaskId
    intent: Update a translation task
    question: Can I edit the details of an existing translation task?
  - id: getTasksByTaskIdLanguages
    intent: List languages a task is available in
    question: Which languages is a given translation task available in?
  - id: getTasksByTaskIdLanguagesByLanguageIdAssignees
    intent: List assignees for a task language
    question: Who is assigned to translate a particular language of a task?
  - id: getTasksByTaskIdLanguagesByLanguageIdRelationshipsAssignees
    intent: List assignee relationships for a task language
    question: Can I see the assignee relationships for a task language?
  phrasing_ops: 9
  slug: transifex-tasks-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Team Memberships API from Transifex — 2 operation(s) for team memberships.
  name: Transifex Team Memberships API
  phrasing_intents:
  - id: getTeamMemberships
    intent: List team memberships
    question: Who are the members of a team in an organization?
  - id: postTeamMemberships
    intent: Add a user to a team
    question: How do I add a user to a team?
  - id: deleteTeamMembershipsByTeamMembershipId
    intent: Remove a user from a team
    question: How do I remove a user from a team?
  - id: getTeamMembershipsByTeamMembershipId
    intent: Get one team membership
    question: What role does a specific team membership hold?
  - id: patchTeamMembershipsByTeamMembershipId
    intent: Change a team membership's role
    question: Can I change a team member's role?
  phrasing_ops: 5
  slug: transifex-team-memberships-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Teams API from Transifex — 4 operation(s) for teams.
  name: Transifex Teams API
  phrasing_intents:
  - id: getTeams
    intent: List teams in an organization
    question: Which teams belong to my organization?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team?
  - id: deleteTeamsByTeamId
    intent: Delete a team
    question: How do I delete a team?
  - id: getTeamsByTeamId
    intent: Get a team's details
    question: What are the details of a team?
  - id: patchTeamsByTeamId
    intent: Update a team
    question: Can I rename or change a team's details?
  - id: getTeamsByTeamIdManagers
    intent: List a team's managers
    question: Who are the managers of a team?
  - id: deleteTeamsByTeamIdRelationshipsManagers
    intent: Remove managers from a team
    question: How do I take managers off a team?
  - id: getTeamsByTeamIdRelationshipsManagers
    intent: Get a team's manager relationships
    question: Can I get the manager relationship links for a team?
  phrasing_ops: 10
  slug: transifex-teams-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: The Translation Memory API from Transifex — 4 operation(s) for translation memory.
  name: Transifex Translation Memory API
  phrasing_intents:
  - id: postTmxAsyncDownloads
    intent: Request a TMX file download
    question: How do I export all my translation memory entries as a TMX file?
  - id: getTmxAsyncDownloadsByTmxAsyncDownloadId
    intent: Check a TMX file download job
    question: Has my translation memory TMX download finished?
  - id: postTmxAsyncUploads
    intent: Upload a TMX file to a project
    question: How do I import a TMX file into a project?
  - id: getTmxAsyncUploadsByTmxAsyncUploadId
    intent: Check a TMX file upload job
    question: Has my TMX file upload finished?
  phrasing_ops: 4
  slug: transifex-translation-memory-api
- baseURL: https://rest.api.transifex.com
  baseurl_source: declared
  description: Represents Transifex's users.
  name: Transifex Users API
  phrasing_intents:
  - id: getUsersByUserId
    intent: Get a user's details
    question: How do I look up a user by their user ID?
  phrasing_ops: 1
  slug: transifex-users-api
artifact_total: 52
collections:
- collection_type: open
  name: Transifex Activity Reports API
  slug: open-transifex-activity-reports-api
- collection_type: open
  name: Transifex Activity Reports Context Screenshots API
  slug: open-transifex-context-screenshots-api
- collection_type: open
  name: Transifex Activity Reports Glossaries API
  slug: open-transifex-glossaries-api
- collection_type: open
  name: Transifex Activity Reports I18n Formats API
  slug: open-transifex-i18n-formats-api
- collection_type: open
  name: Transifex Activity Reports Languages API
  slug: open-transifex-languages-api
- collection_type: open
  name: Transifex Activity Reports Organizations API
  slug: open-transifex-organizations-api
- collection_type: open
  name: Transifex Activity Reports Project Webhooks API
  slug: open-transifex-project-webhooks-api
- collection_type: open
  name: Transifex Activity Reports Projects API
  slug: open-transifex-projects-api
- collection_type: open
  name: Transifex Activity Reports Resource String Comments API
  slug: open-transifex-resource-string-comments-api
- collection_type: open
  name: Transifex Activity Reports Resource Strings API
  slug: open-transifex-resource-strings-api
- collection_type: open
  name: Transifex Activity Reports Resource Translations API
  slug: open-transifex-resource-translations-api
- collection_type: open
  name: Transifex Activity Reports Resources API
  slug: open-transifex-resources-api
- collection_type: open
  name: Transifex Activity Reports Statistics API
  slug: open-transifex-statistics-api
- collection_type: open
  name: Transifex Activity Reports Tasks API
  slug: open-transifex-tasks-api
- collection_type: open
  name: Transifex Activity Reports Team Memberships API
  slug: open-transifex-team-memberships-api
- collection_type: open
  name: Transifex Activity Reports Teams API
  slug: open-transifex-teams-api
- collection_type: open
  name: Transifex Activity Reports Translation Memory API
  slug: open-transifex-translation-memory-api
- collection_type: open
  name: Transifex Activity Reports Users API
  slug: open-transifex-users-api
common:
- group: other
  href: https://artifacts.apis.io/transifex/capabilities/transifex-capability-edges.yml
  title: Transifex Business Capability Map
  type: CapabilityMap
  url: capabilities/transifex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transifex/agentic-access/transifex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transifex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/transifex/security/transifex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transifex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/transifex/authentication/transifex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transifex-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.transifex.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.transifex.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/transifex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/transifex
- group: company
  title: ''
  type: Blog
  url: https://www.transifex.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transifex.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.transifex.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/transifex
- group: commercial
  href: https://artifacts.apis.io/transifex/plans/transifex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transifex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/transifex/rate-limits/transifex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/transifex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/transifex/finops/transifex-finops.yml
  title: ''
  type: FinOps
  url: finops/transifex-finops.yml
created: '2026-06-13'
description: Transifex is a cloud-based localization management platform that enables development and content teams to translate software, websites, mobile apps, and digital content at scale. The Transifex REST API v3 provides programmatic access to manage translation projects, resources, language teams, and translation memory. Developers can automate localization workflows, push and pull source strings, trigger translation jobs, and integrate continuous localization into CI/CD pipelines. The platform supports OAuth 2.0 and bearer token authentication, with SDKs available for Python, JavaScript, Swift, Java, and a Go-based CLI tool.
examples:
- key_count: 1
  name: Create Project
  slug: create-project
- key_count: 1
  name: Download Translations
  slug: download-translations
- key_count: 1
  name: Project Response
  slug: project-response
- key_count: 1
  name: Project Webhook
  slug: project-webhook
- key_count: 1
  name: Resource String
  slug: resource-string
- key_count: 1
  name: Resource Translation
  slug: resource-translation
- key_count: 1
  name: Upload Source Strings
  slug: upload-source-strings
finops:
- has_sources: false
  method: generated
  name: Transifex Finops
  primary_unit: ''
  service_category: ''
  slug: transifex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transifex.png
json_schemas:
- name: Transifex API
  property_count: 0
  slug: transifex
jsonld:
- class_count: 9
  name: Transifex Context
  property_count: 14
  slug: transifex-context
layout: provider
modified: '2026-09-16'
name: Transifex
nav: Providers
network: true
overview: 'Transifex publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Activity Reports API, Context Screenshots API, Glossaries API, and 15 more. Tagged areas include Localization, Translation, i18n, L10n, and Language.


  The Transifex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Transifex''s developer surface includes authentication, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Transifex Plans Pricing
  plan_count: 3
  slug: transifex-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Transifex Rate Limits
  slug: transifex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Transifex — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: transifex-jsonschema-spectral-rules
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.1
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.2
    catalog_earned_first_party: 0.0
    catalog_gap: 50.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 79.2
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 39.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transifex/transifex-2026-06-20T195541.png
security:
- kind: authentication
  name: Transifex Authentication
  slug: transifex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Transifex Domain Security
  slug: transifex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transifex
tags:
- Localization
- Translation
- i18n
- L10n
- Language
- Content Management
- Workflow Automation
- Internationalization
website: https://www.transifex.com
---
