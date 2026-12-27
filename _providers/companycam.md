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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 0
  name: CompanyCam Agentic Access
  operation_count: 62
  slug: companycam-agentic-access
  summary_line: 62 operations · 32 acting
api_count: 1
apis:
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Checklists API from CompanyCam — 1 operation(s) for checklists.
  name: CompanyCam Checklists API
  phrasing_intents:
  - id: listChecklists
    intent: List inspection checklists
    question: What checklists are available for site inspections?
  phrasing_ops: 1
  slug: companycam-checklists-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Company API from CompanyCam — 1 operation(s) for company.
  name: CompanyCam Company API
  phrasing_intents:
  - id: getCurrentCompany
    intent: Get my company's details
    question: What company details does the API return for my account?
  phrasing_ops: 1
  slug: companycam-company-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Groups API from CompanyCam — 2 operation(s) for groups.
  name: CompanyCam Groups API
  phrasing_intents:
  - id: listGroups
    intent: List groups
    question: Which groups have been created in CompanyCam?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group?
  - id: getGroup
    intent: Retrieve a group
    question: What are the details of a group?
  - id: updateGroup
    intent: Update a group
    question: How do I rename or change a group?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 5
  slug: companycam-groups-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Photos API from CompanyCam — 5 operation(s) for photos.
  name: CompanyCam Photos API
  phrasing_intents:
  - id: listPhotos
    intent: List photos taken on site
    question: Which photos were taken on a project between two dates?
  - id: getPhoto
    intent: Get a photo
    question: How do I fetch one photo by its ID?
  - id: updatePhoto
    intent: Update a photo
    question: Can I change the details of an existing photo?
  - id: deletePhoto
    intent: Delete a photo
    question: How do I delete a photo from a project?
  - id: listPhotoTags
    intent: List tags on a photo
    question: Which tags are attached to a particular photo?
  - id: createPhotoTags
    intent: Add tags to a photo
    question: How do I tag a photo with new labels?
  - id: listPhotoComments
    intent: List comments on a photo
    question: Who has commented on a photo and what did they say?
  - id: createPhotoComment
    intent: Comment on a photo
    question: How do I leave a comment on a photo?
  phrasing_ops: 9
  slug: companycam-photos-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Projects API from CompanyCam — 17 operation(s) for projects.
  name: CompanyCam Projects API
  phrasing_intents:
  - id: listProjects
    intent: List construction projects
    question: Which construction projects do we have in CompanyCam?
  - id: createProject
    intent: Create a construction project
    question: How do I create a new construction project?
  - id: getProject
    intent: Retrieve a construction project
    question: What are the details of one construction project?
  - id: updateProject
    intent: Update a construction project
    question: How do I change the address or geofence of an existing project?
  - id: deleteProject
    intent: Delete a construction project
    question: How do I permanently delete a construction project?
  - id: archiveProject
    intent: Archive a construction project
    question: How do I archive a project instead of deleting it?
  - id: restoreProject
    intent: Restore an archived construction project
    question: How do I bring back an archived project?
  - id: listProjectPhotos
    intent: List photos taken at a project
    question: Which photos have been taken at a construction site?
  phrasing_ops: 27
  slug: companycam-projects-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Tags API from CompanyCam — 2 operation(s) for tags.
  name: CompanyCam Tags API
  phrasing_intents:
  - id: listTags
    intent: List all tags
    question: What tags have been created in CompanyCam?
  - id: createTag
    intent: Create a tag
    question: How do I add a new tag for organizing photos?
  - id: getTag
    intent: Retrieve a tag
    question: What is the name and ID of a specific tag?
  - id: updateTag
    intent: Update a tag
    question: Can I rename an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: How do I remove a tag I no longer use?
  phrasing_ops: 5
  slug: companycam-tags-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Templates API from CompanyCam — 1 operation(s) for templates.
  name: CompanyCam Templates API
  phrasing_intents:
  - id: listChecklistTemplates
    intent: List checklist templates
    question: What checklist templates are available for creating new checklists?
  phrasing_ops: 1
  slug: companycam-templates-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Users API from CompanyCam — 3 operation(s) for users.
  name: CompanyCam Users API
  phrasing_intents:
  - id: getCurrentUser
    intent: Get the signed-in user
    question: Who am I logged in as?
  - id: listUsers
    intent: List all users
    question: Which users exist in the account?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the account?
  - id: getUser
    intent: Get a user
    question: What are the details of one user?
  - id: updateUser
    intent: Update a user
    question: How do I change a user's email or phone number?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the account?
  phrasing_ops: 6
  slug: companycam-users-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Videos API from CompanyCam — 2 operation(s) for videos.
  name: CompanyCam Videos API
  phrasing_intents:
  - id: listVideos
    intent: List videos captured on site
    question: Which videos were captured on a construction site?
  - id: getVideo
    intent: Get a video's playback URL
    question: How do I get the playback URL for a video?
  phrasing_ops: 2
  slug: companycam-videos-api
- baseURL: https://api.companycam.com/v2
  baseurl_source: declared
  description: The Webhooks API from CompanyCam — 2 operation(s) for webhooks.
  name: CompanyCam Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are registered on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I send CompanyCam events to my own endpoint?
  - id: getWebhook
    intent: Retrieve a webhook
    question: What URL and scopes does a particular webhook have?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop events being sent to an endpoint I no longer use?
  phrasing_ops: 5
  slug: companycam-webhooks-api
artifact_total: 35
asyncapis:
- description: ''
  name: Companycam Webhooks
  slug: companycam-webhooks
collections:
- collection_type: open
  name: Core Checklists API
  slug: open-companycam-checklists-api
- collection_type: open
  name: Core Checklists Company API
  slug: open-companycam-company-api
- collection_type: open
  name: Core Checklists Groups API
  slug: open-companycam-groups-api
- collection_type: open
  name: Core Checklists Photos API
  slug: open-companycam-photos-api
- collection_type: open
  name: Core Checklists Projects API
  slug: open-companycam-projects-api
- collection_type: open
  name: Core Checklists Tags API
  slug: open-companycam-tags-api
- collection_type: open
  name: Core Checklists Templates API
  slug: open-companycam-templates-api
- collection_type: open
  name: Core Checklists Users API
  slug: open-companycam-users-api
- collection_type: open
  name: API Collection
  slug: open-companycam-v2
- collection_type: open
  name: Core Checklists Videos API
  slug: open-companycam-videos-api
- collection_type: open
  name: Core Checklists Webhooks API
  slug: open-companycam-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/companycam/capabilities/companycam-capability-edges.yml
  title: CompanyCam Business Capability Map
  type: CapabilityMap
  url: capabilities/companycam-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/companycam/plans/companycam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/companycam-plans-pricing.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/companycam/overview
- group: company
  title: ''
  type: Website
  url: https://companycam.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.companycam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.companycam.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.companycam.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.companycam.com/docs/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://companycam.readme.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.companycam.com
- group: operate
  title: ''
  type: Support
  url: https://help.companycam.com
- group: company
  title: ''
  type: Blog
  url: https://companycam.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CompanyCam
- group: commercial
  title: ''
  type: Pricing
  url: https://companycam.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.companycam.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://companycam.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://companycam.com/privacy
- group: build
  href: https://artifacts.apis.io/companycam/openapi/companycam-v2.postman_collection.json
  title: ''
  type: Postman
  url: openapi/companycam-v2.postman_collection.json
- group: agent
  href: https://artifacts.apis.io/companycam/llms/companycam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/companycam-llms.txt
- group: build
  href: https://artifacts.apis.io/companycam/packages/companycam-packages.yml
  title: ''
  type: SDKs
  url: packages/companycam-packages.yml
- group: build
  href: https://artifacts.apis.io/companycam/packages/companycam-packages.yml
  title: ''
  type: Packages
  url: packages/companycam-packages.yml
- group: auth
  href: https://artifacts.apis.io/companycam/authentication/companycam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/companycam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/companycam/scopes/companycam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/companycam-scopes.yml
- group: design
  href: https://artifacts.apis.io/companycam/conventions/companycam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/companycam-conventions.yml
- group: operate
  href: https://artifacts.apis.io/companycam/rate-limits/companycam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/companycam-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/companycam/errors/companycam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/companycam-problem-types.yml
- group: design
  href: https://artifacts.apis.io/companycam/lifecycle/companycam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/companycam-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/companycam/conformance/companycam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/companycam-conformance.yml
- group: operate
  href: https://artifacts.apis.io/companycam/changelog/companycam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/companycam-changelog.yml
- group: design
  href: https://artifacts.apis.io/companycam/data-model/companycam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/companycam-data-model.yml
- group: design
  href: https://artifacts.apis.io/companycam/asyncapi/companycam-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/companycam-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/companycam/well-known/companycam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/companycam-well-known.yml
- group: auth
  href: https://artifacts.apis.io/companycam/well-known/companycam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/companycam-security.txt
- group: auth
  href: https://artifacts.apis.io/companycam/well-known/companycam-security.txt
  title: ''
  type: Security
  url: well-known/companycam-security.txt
- group: auth
  href: https://artifacts.apis.io/companycam/security/companycam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/companycam-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/companycam/security/companycam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/companycam-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/companycam/agentic-access/companycam-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/companycam-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/companycam/mcp/companycam-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/companycam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/companycam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/companycam/overlays/companycam-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/companycam-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/companycam/terms/companycam-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/companycam-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/companycam/privacy/companycam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/companycam-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/companycam/eligibility/companycam-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/companycam-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/companycam/ai-preferences/companycam-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/companycam-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/companycam/data-license/companycam-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/companycam-data-license.yml
created: '2026-07-17'
description: CompanyCam is a photo-based job-site documentation platform for contractors and the trades — roofing, restoration, solar, home services and construction. Its mobile apps capture location- and time-stamped photos and videos that sync to a shared, project-organized workspace so crews, offices and clients stay aligned. The CompanyCam Core API (v2) is a REST API over projects, photos, videos, users, groups, tags, comments, documents, checklists and webhooks, secured with Bearer access tokens or OAuth 2.0 (authorization-code with PKCE and refresh tokens). It publishes an official OpenAPI 3.0 description, a Postman collection, granular per-resource OAuth scopes advertised via RFC 8414 metadata, HMAC-signed webhooks, and per-method rate limits. CompanyCam is backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: CompanyCam Finops
  primary_unit: subscription
  service_category: ''
  slug: companycam-finops
  template: false
image: https://cdn.companycam.com/dist/img/site/favicon-96x96-2021.png
layout: provider
modified: '2026-07-18'
name: CompanyCam
nav: Providers
network: true
overview: 'CompanyCam publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Checklists API, Company API, Groups API, and 7 more. Tagged areas include Company, Construction, Photos, Field Service Management, and Project Management.


  The CompanyCam catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  CompanyCam''s developer surface includes documentation, API reference, getting-started guide, changelog, support, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: CompanyCam Plans Pricing
  plan_count: 4
  slug: companycam-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 4
  name: CompanyCam Rate Limits
  slug: companycam-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: CompanyCam API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 3
    warn: 4
  slug: companycam-rules
scopes:
- name: CompanyCam Scopes
  scope_count: 54
  slug: companycam-scopes
  summary_line: 54 scopes · authorizationCode
score:
  band: exemplar
  composite: 70.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 66.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.33
  coverage:
    artifact_dirs: 41
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 63.4
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 78.6
  previous_composite: 70.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/companycam/companycam-2026-07-25T210145.png
security:
- kind: authentication
  name: CompanyCam Authentication
  slug: companycam-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: CompanyCam Domain Security
  slug: companycam-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CompanyCam Vulnerability Disclosure
  slug: companycam-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: CompanyCam Trust Center
  slug: companycam-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Document a job site in CompanyCam
  slug: companycam-document-a-project
  url: https://artifacts.apis.io/companycam/skills/companycam-document-a-project.md
- name: Connect a CompanyCam account via OAuth 2.0
  slug: companycam-oauth-connect
  url: https://artifacts.apis.io/companycam/skills/companycam-oauth-connect.md
- name: Subscribe to CompanyCam webhooks and verify deliveries
  slug: companycam-subscribe-to-webhooks
  url: https://artifacts.apis.io/companycam/skills/companycam-subscribe-to-webhooks.md
slug: companycam
tags:
- Company
- Construction
- Photos
- Field Service Management
- Project Management
- Contractors
- Documentation
- Webhook
website: https://companycam.com/
---
