---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 44
  human_in_the_loop: 1
  name: Credentially Agentic Access
  operation_count: 81
  slug: credentially-agentic-access
  summary_line: 81 operations · 44 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile's compliance packages management proxy endpoints
  name: Credentially Compliance-packages API
  phrasing_intents:
  - id: getProfileCompliancePackages
    intent: List a profile's assigned compliance packages
    question: Which compliance packages are assigned to a given profile?
  - id: assign
    intent: Assign compliance packages to a profile
    question: How do I assign compliance packages to a profile?
  - id: getOrganisationCompliancePackages
    intent: List all compliance packages in the organisation
    question: What compliance packages does the organisation offer?
  phrasing_ops: 3
  slug: credentially-compliance-packages-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: DBS check lookup and refresh endpoints
  name: Credentially DBS API
  phrasing_intents:
  - id: getProfileDbsChecks
    intent: List a profile's DBS checks
    question: What DBS checks have been run on a profile?
  - id: updateProfileDbsCheck
    intent: Create or refresh a DBS check
    question: How do I add a DBS check to a profile?
  - id: getProfileDbsCheck
    intent: Get one DBS check
    question: What does one DBS check on a profile show?
  phrasing_ops: 3
  slug: credentially-dbs-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Dictionary lookup endpoints for custom profile field values
  name: Credentially Dictionary API
  phrasing_intents:
  - id: getDictionaryValues
    intent: Get allowed values for a custom field dictionary
    question: What values can I pick for a custom profile field?
  phrasing_ops: 1
  slug: credentially-dictionary-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Automated document data extraction and validation endpoints
  name: Credentially Document Auto-fill API
  phrasing_intents:
  - id: autoFillProcess
    intent: Process and auto-fill a new document
    question: How do I extract fields from a newly uploaded document and get OCR metadata back?
  - id: autoFillExisting
    intent: Auto-fill fields from an existing document
    question: How do I extract structured values from a document already stored in Credentially?
  phrasing_ops: 2
  slug: credentially-document-auto-fill-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Document management proxy endpoints
  name: Credentially Documents API
  phrasing_intents:
  - id: getDocuments
    intent: Get a profile's documents with OCR
    question: How do I fetch the documents stored for a profile?
  - id: uploadDocument
    intent: Upload a document for a profile
    question: How do I upload a new document for a profile?
  - id: reject
    intent: Reject a document file
    question: How do I decline a specific document and file?
  - id: approve_1
    intent: Approve a document file
    question: How do I approve a specific document file?
  - id: downloadFile
    intent: Download a document file
    question: How do I download a file by its id?
  - id: getDocumentTypes
    intent: List an organisation's document types
    question: What document types does an organisation accept?
  phrasing_ops: 6
  slug: credentially-documents-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placement data scoped to a specific employee.
  name: Credentially Employee Placements API
  phrasing_intents:
  - id: getEmployeePlacementNotes
    intent: List an employee's placement notes
    question: What notes have been recorded on an employee's placements?
  - id: getActivePendingPlacements
    intent: List an employee's active and pending placements
    question: Which placements are still active or pending for an employee?
  phrasing_ops: 2
  slug: credentially-employee-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped jurisdictions a placement can reference (read-only).
  name: Credentially Jurisdictions API
  phrasing_intents:
  - id: get_4
    intent: Look up a jurisdiction by public id
    question: How do I get the details of a jurisdiction when I only have its public id?
  - id: list_6
    intent: List jurisdictions
    question: Which jurisdictions are available in the public API?
  phrasing_ops: 2
  slug: credentially-jurisdictions-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped classifications for placement locations (read-only).
  name: Credentially Location Types API
  phrasing_intents:
  - id: get_3
    intent: Look up a location type by public id
    question: What does a location type record contain, given its public id?
  - id: list_5
    intent: List location types
    question: Which location types are available to classify addresses?
  phrasing_ops: 2
  slug: credentially-location-types-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Facilities / sites where placements occur. Each belongs to one jurisdiction.
  name: Credentially Locations API
  phrasing_intents:
  - id: get_2
    intent: Get a location by public id
    question: How do I look up a location using its public id?
  - id: update_3
    intent: Update a location
    question: How do I change the name or jurisdiction of a location?
  - id: delete_2
    intent: Delete a location
    question: How do I delete a location?
  - id: list_2
    intent: List locations
    question: Which locations are registered?
  - id: create_2
    intent: Create a location
    question: How do I add a new location?
  phrasing_ops: 5
  slug: credentially-locations-api
- baseURL: https://app.credentially.io/webhook-gateway
  baseurl_source: contract
  description: API for fetching metadata
  name: Credentially Meta API
  phrasing_intents:
  - id: getAvailableEventTypes
    intent: List webhook event types
    question: Which webhook events can I subscribe to?
  phrasing_ops: 1
  slug: credentially-meta-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Organisation group member management endpoints
  name: Credentially Organisation Groups API
  phrasing_intents:
  - id: loadMembers
    intent: List members of an organisation group
    question: Who are the members of a job title group?
  - id: addMembers
    intent: Add members to an organisation group
    question: How do I add people to a job title group?
  - id: deleteMembers
    intent: Remove members from an organisation group
    question: How do I remove people from a job title group?
  phrasing_ops: 3
  slug: credentially-organisation-groups-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Notes attached to a placement — free-text annotations.
  name: Credentially Placement Notes API
  phrasing_intents:
  - id: getNotes
    intent: List notes on a placement
    question: What notes have been added to a placement?
  - id: addNote
    intent: Add a note to a placement
    question: How do I annotate a placement with a note?
  - id: deleteNote
    intent: Delete a note from a placement
    question: Can I remove a note from a placement?
  phrasing_ops: 3
  slug: credentially-placement-notes-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Org-scoped roles a placement can reference (e.g. Band 6 RN).
  name: Credentially Placement Roles API
  phrasing_intents:
  - id: get_1
    intent: Look up a placement role
    question: What does a specific placement role describe?
  - id: update_2
    intent: Rename or edit a placement role
    question: Can I change the name of an existing placement role?
  - id: delete_1
    intent: Delete a placement role
    question: Can I remove a placement role I no longer use?
  - id: list_1
    intent: List placement roles
    question: Which placement roles are available for applications?
  - id: create_1
    intent: Create a placement role
    question: How do I add a new placement role for applications?
  phrasing_ops: 5
  slug: credentially-placement-roles-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placement lifecycle proxy endpoints — assignment of an employee to a location + role within the organisation.
  name: Credentially Placements API
  phrasing_intents:
  - id: assignStage
    intent: Move a placement to a board stage
    question: How do I put a placement on a hiring board stage?
  - id: removeFromBoard
    intent: Remove a placement from the board
    question: How do I take a placement off the hiring board?
  - id: get
    intent: Get a placement
    question: What role and location is a placement for?
  - id: update_1
    intent: Update a placement's role, location and dates
    question: How do I change the role or location on an existing placement?
  - id: delete
    intent: Hard-delete a placement
    question: Can I hard-delete a placement that hasn't started yet?
  - id: moveStagePrev
    intent: Move a placement to the previous stage
    question: How do I step a placement back to the previous enabled stage?
  - id: moveStageNext
    intent: Move a placement to the next stage
    question: How do I advance a placement to the next enabled stage?
  - id: cancel
    intent: Cancel a placement
    question: How do I cancel a placement that hasn't started?
  phrasing_ops: 12
  slug: credentially-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Organisation groups proxy endpoints
  name: Credentially Profile Groups API
  phrasing_intents:
  - id: loadAllGroups
    intent: List organisation profile groups
    question: Which organisation groups exist in my profile?
  - id: createGroup
    intent: Create an organisation profile group
    question: How do I create a new group for my organisation's profiles?
  - id: deleteGroup
    intent: Delete an organisation profile group
    question: Can I delete a profile group by its public ID?
  - id: updateGroup
    intent: Update an organisation profile group
    question: How do I rename an existing profile group?
  phrasing_ops: 4
  slug: credentially-profile-groups-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile management proxy endpoints
  name: Credentially Profiles API
  phrasing_intents:
  - id: loadProfileTags
    intent: List tags on a profile
    question: Which tags are assigned to a profile?
  - id: updateProfileTags
    intent: Replace a profile's tags
    question: How do I replace all tags on a profile with a new set?
  - id: forceActivateProfile
    intent: Force a candidate to ACTIVE
    question: How do I make an imported or invited candidate active without an invitation?
  - id: archiveProfile
    intent: Archive a profile
    question: How do I archive a profile within the organisation?
  - id: activateProfile
    intent: Reactivate an archived profile
    question: How do I bring back a profile I previously archived?
  - id: loadProfiles
    intent: List profiles in the organisation
    question: Which profiles exist in our organisation?
  - id: createProfile
    intent: Create a profile and invite them
    question: How do I create a new profile and invite them by email?
  - id: updateProfileFields
    intent: Update fields on an existing profile
    question: How do I update custom fields on a profile I already have?
  phrasing_ops: 17
  slug: credentially-profiles-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Profile reference status lookup endpoints
  name: Credentially References API
  phrasing_intents:
  - id: getProfileReferences
    intent: Get a profile's reference history
    question: What reference titles and employment dates does a profile have?
  phrasing_ops: 1
  slug: credentially-references-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Right to work status lookup endpoints
  name: Credentially Right to Work API
  phrasing_intents:
  - id: getProfileRightToWork
    intent: Get a profile's right to work outcome
    question: Has this person been approved to work in the UK?
  phrasing_ops: 1
  slug: credentially-right-to-work-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Placements scoped to a Kanban stage — board column reads + bulk-move.
  name: Credentially Stage Placements API
  phrasing_intents:
  - id: bulkAdd
    intent: Bulk add placements to a stage
    question: How do I add many placements to a stage in one request?
  - id: list_3
    intent: List placements on a stage
    question: Which placements are assigned to a stage?
  phrasing_ops: 2
  slug: credentially-stage-placements-api
- baseURL: https://app.credentially.io/gateway
  baseurl_source: declared
  description: Kanban placement stages — per-org column definitions for the placements board.
  name: Credentially Stages API
  phrasing_intents:
  - id: update
    intent: Rename, recolor or toggle a stage
    question: How do I rename a stage or change its colour?
  - id: reorder
    intent: Reorder every stage in an org
    question: How do I change the left-to-right order of all stages?
  - id: list_4
    intent: List stages with cap meta
    question: What stages exist in my org and in what order?
  phrasing_ops: 3
  slug: credentially-stages-api
- baseURL: https://app.credentially.io/webhook-gateway
  baseurl_source: contract
  description: API for managing webhook callback subscriptions
  name: Credentially Subscriptions API
  phrasing_intents:
  - id: getSubscriptions
    intent: List webhook subscriptions
    question: Which webhook subscriptions does my organization have?
  - id: createSubscription
    intent: Subscribe a callback URL to events
    question: How do I get webhook events sent to my own endpoint?
  - id: deleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop webhook events going to a callback URL?
  phrasing_ops: 3
  slug: credentially-subscriptions-api
artifact_total: 54
asyncapis:
- description: ''
  name: Credentially Webhooks
  slug: credentially-webhooks
collections:
- collection_type: open
  name: Credentially Public Compliance-packages API
  slug: open-credentially-compliance-packages-api
- collection_type: open
  name: Credentially Public Compliance-packages DBS API
  slug: open-credentially-dbs-api
- collection_type: open
  name: Credentially Public Compliance-packages Dictionary API
  slug: open-credentially-dictionary-api
- collection_type: open
  name: Credentially Public Compliance-packages Document Auto-fill API
  slug: open-credentially-document-auto-fill-api
- collection_type: open
  name: Credentially Public Compliance-packages Documents API
  slug: open-credentially-documents-api
- collection_type: open
  name: Credentially Public Compliance-packages Employee Placements API
  slug: open-credentially-employee-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Jurisdictions API
  slug: open-credentially-jurisdictions-api
- collection_type: open
  name: Credentially Public Compliance-packages Location Types API
  slug: open-credentially-location-types-api
- collection_type: open
  name: Credentially Public Compliance-packages Locations API
  slug: open-credentially-locations-api
- collection_type: open
  name: Credentially Public Compliance-packages Meta API
  slug: open-credentially-meta-api
- collection_type: open
  name: Credentially Public Compliance-packages Organisation Groups API
  slug: open-credentially-organisation-groups-api
- collection_type: open
  name: Credentially Public Compliance-packages Placement Notes API
  slug: open-credentially-placement-notes-api
- collection_type: open
  name: Credentially Public Compliance-packages Placement Roles API
  slug: open-credentially-placement-roles-api
- collection_type: open
  name: Credentially Public Compliance-packages Placements API
  slug: open-credentially-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Profile Groups API
  slug: open-credentially-profile-groups-api
- collection_type: open
  name: Credentially Public Compliance-packages Profiles API
  slug: open-credentially-profiles-api
- collection_type: open
  name: Credentially Public Compliance-packages References API
  slug: open-credentially-references-api
- collection_type: open
  name: Credentially Public Compliance-packages Right to Work API
  slug: open-credentially-right-to-work-api
- collection_type: open
  name: Credentially Public Compliance-packages Stage Placements API
  slug: open-credentially-stage-placements-api
- collection_type: open
  name: Credentially Public Compliance-packages Stages API
  slug: open-credentially-stages-api
- collection_type: open
  name: Credentially Public Compliance-packages Subscriptions API
  slug: open-credentially-subscriptions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/credentially/overview
- group: commercial
  href: https://artifacts.apis.io/credentially/plans/credentially-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/credentially-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/credentially/capabilities/credentially-capability-edges.yml
  title: Credentially Business Capability Map
  type: CapabilityMap
  url: capabilities/credentially-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/credentially/overlays/credentially-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/credentially-gateway-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://credentially.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: docs
  title: ''
  type: Documentation
  url: https://credentially.readme.io/
- group: docs
  title: ''
  type: APIReference
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://credentially.readme.io/reference/getting-started-with-your-api
- group: operate
  title: ''
  type: Support
  url: https://credentially.my.site.com/s/KnowledgeHub
- group: company
  title: ''
  type: Blog
  url: https://www.credentially.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Credentially
- group: commercial
  title: ''
  type: Pricing
  url: https://www.credentially.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.credentially.io/book-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.credentially.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.credentially.io/terms-policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.credentially.io/terms-policies/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.credentially.io/
- group: auth
  title: ''
  type: Compliance
  url: https://www.credentially.io/security
- group: build
  title: ''
  type: Integrations
  url: https://www.credentially.io/integrations
- group: auth
  href: https://artifacts.apis.io/credentially/authentication/credentially-authentication.yml
  title: ''
  type: Authentication
  url: authentication/credentially-authentication.yml
- group: auth
  href: https://artifacts.apis.io/credentially/security/credentially-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/credentially-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/credentially/security/credentially-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/credentially-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/credentially/agentic-access/credentially-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/credentially-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/credentially/mcp/credentially-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/credentially-mcp.yml
- group: agent
  href: https://artifacts.apis.io/credentially/llms/credentially-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/credentially-llms.txt
- group: design
  href: https://artifacts.apis.io/credentially/conformance/credentially-conformance.yml
  title: ''
  type: Conformance
  url: conformance/credentially-conformance.yml
- group: design
  href: https://artifacts.apis.io/credentially/errors/credentially-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/credentially-problem-types.yml
- group: design
  href: https://artifacts.apis.io/credentially/lifecycle/credentially-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/credentially-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/credentially/sandbox/credentially-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/credentially-sandbox.yml
- group: design
  href: https://artifacts.apis.io/credentially/conventions/credentially-conventions.yml
  title: ''
  type: Conventions
  url: conventions/credentially-conventions.yml
- group: design
  href: https://artifacts.apis.io/credentially/data-model/credentially-data-model.yml
  title: ''
  type: DataModel
  url: data-model/credentially-data-model.yml
- group: design
  href: https://artifacts.apis.io/credentially/asyncapi/credentially-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/credentially-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/credentially/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/credentially/terms/credentially-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/credentially-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/credentially/privacy/credentially-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/credentially-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/credentially/compliance/credentially-compliance.yml
  title: ''
  type: Attestations
  url: compliance/credentially-compliance.yml
created: '2026-07-17'
description: Credentially is a UK-founded, healthcare-only onboarding and compliance automation platform used by NHS trusts, private providers, urgent care and clinical staffing agencies in the UK and US. It brings pre-employment checks, DBS and right-to-work validation, primary source verification, credentialing and continuous compliance monitoring onto one platform, cutting the platform-managed steps of onboarding clinical staff from an industry average of around 60 days to as little as 5. The Credentially Public API (OpenAPI 3.1) exposes profiles, placements, documents with OCR auto-fill, DBS checks, references, right-to-work status and compliance packages, with a companion Webhook API for state-change events.
finops:
- has_sources: true
  method: derived
  name: Credentially Finops
  primary_unit: ''
  service_category: ''
  slug: credentially-finops
  template: true
image: https://cdn.prod.website-files.com/67f6367b305814423f88598b/6839b1c0c6313ba54fe9856d_5e3042f6ca409a0e92b09c9e_1231.png
layout: provider
modified: '2026-07-18'
name: Credentially
nav: Providers
network: true
overview: 'Credentially publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Compliance-packages API, DBS API, Dictionary API, and 18 more. Tagged areas include Healthcare, Credentialing, Compliance, Onboarding, and Workforce.


  The Credentially catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Credentially''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Credentially Plans Pricing
  plan_count: 0
  slug: credentially-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Credentially API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 12
  slug: credentially-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 12.1
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.39
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 65.7
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/credentially/credentially-2026-07-25T210710.png
security:
- kind: authentication
  name: Credentially Authentication
  slug: credentially-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Credentially Domain Security
  slug: credentially-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Credentially Trust Center
  slug: credentially-trust-center
  summary_line: ISO/IEC 27001:2022, Cyber Essentials Plus, NHS Data Security and Protection Toolkit (Standards Exceeded), NHS DTAC, GDPR, ICO registered
skill_count: 4
skills:
- name: Assign compliance packages and read check status
  slug: credentially-compliance-monitoring
  url: https://artifacts.apis.io/credentially/skills/credentially-compliance-monitoring.md
- name: Upload and verify a profile document
  slug: credentially-document-verification
  url: https://artifacts.apis.io/credentially/skills/credentially-document-verification.md
- name: Onboard a clinician profile
  slug: credentially-onboard-clinician
  url: https://artifacts.apis.io/credentially/skills/credentially-onboard-clinician.md
- name: Subscribe to Credentially webhooks
  slug: credentially-webhooks-subscription
  url: https://artifacts.apis.io/credentially/skills/credentially-webhooks-subscription.md
slug: credentially
tags:
- Healthcare
- Credentialing
- Compliance
- Onboarding
- Workforce
- Identity Verification
- Background Checks
- NHS
- Company
website: https://credentially.io/
---
