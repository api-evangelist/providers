---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Google People Agentic Access
  operation_count: 12
  slug: google-people-agentic-access
  summary_line: 12 operations · 6 acting
api_count: 2
apis:
- baseURL: https://people.googleapis.com/v1
  baseurl_source: declared
  description: The People API from Google People — 4 operation(s) for people.
  name: Google People API
  phrasing_intents:
  - id: people.people.get
    intent: Get a person by resource name
    question: How do I look up a contact by its resource name?
  - id: people.people.batchDeleteContacts
    intent: Delete a batch of contacts
    question: Can I remove several contacts from my profile in one request?
  - id: people.people.batchCreateContacts
    intent: Create a batch of new contacts
    question: Can I add many new contacts to my profile in a single request?
  - id: people.people.deleteContact
    intent: Delete a contact
    question: How do I remove a contact from my profile?
  - id: people.people.updateContactPhoto
    intent: Update a contact's photo
    question: How do I set a new profile photo for a contact?
  - id: people.people.deleteContactPhoto
    intent: Delete a contact's photo
    question: How do I clear a contact's profile photo?
  - id: people.people.createContact
    intent: Create a new contact
    question: How do I add a new contact to my profile?
  - id: people.people.searchDirectoryPeople
    intent: Search the domain directory for people
    question: How do I find people in my company's directory by name?
  phrasing_ops: 14
  slug: google-people-people-api
- baseURL: https://people.googleapis.com
  baseurl_source: declared
  description: The OtherContacts API from Google People — 3 operation(s) for othercontacts.
  name: Google People Other Contacts API
  phrasing_intents:
  - id: people.otherContacts.search
    intent: Search other contacts
    question: How do I find people in my other contacts by name or email?
  - id: people.otherContacts.list
    intent: List other contacts
    question: Which contacts are not in any contact group?
  - id: people.otherContacts.copyOtherContactToMyContactsGroup
    intent: Copy an other contact to my contacts
    question: How do I move an other contact into my own contacts group?
  phrasing_ops: 3
  slug: google-people-othercontacts-api
- baseURL: https://people.googleapis.com
  baseurl_source: declared
  description: The Contact Groups API from Google People — 4 operation(s) for contact groups.
  name: Google People Contact Groups API
  phrasing_intents:
  - id: people.contactGroups.create
    intent: Create a contact group
    question: How do I create a new contact group?
  - id: people.contactGroups.list
    intent: List my contact groups
    question: Which contact groups do I have?
  - id: people.contactGroups.get
    intent: Get a contact group
    question: How do I look up one contact group by name?
  - id: people.contactGroups.delete
    intent: Delete a contact group
    question: How do I delete a contact group?
  - id: people.contactGroups.update
    intent: Rename a contact group
    question: How do I rename an existing contact group?
  - id: people.contactGroups.batchGet
    intent: Get several contact groups at once
    question: Can I fetch multiple contact groups by name in one request?
  - id: people.contactGroups.members.modify
    intent: Add or remove members of a group
    question: How do I add people to a contact group?
  phrasing_ops: 7
  slug: google-people-contact-groups-api
artifact_total: 31
collections:
- collection_type: postman
  name: Google People contactGroups API
  slug: postman-google-people-contactgroups-api
- collection_type: postman
  name: Google contactGroups People API
  slug: postman-google-people-people-api
- collection_type: postman
  name: Google People contactGroups people:batchGet API
  slug: postman-google-people-people-batchget-api
- collection_type: postman
  name: Google People contactGroups people:createContact API
  slug: postman-google-people-people-createcontact-api
- collection_type: postman
  name: Google People contactGroups people:searchContacts API
  slug: postman-google-people-people-searchcontacts-api
- collection_type: open
  name: Google People contactGroups API
  slug: open-google-people-contactgroups-api
- collection_type: open
  name: Google contactGroups People API
  slug: open-google-people-people-api
- collection_type: open
  name: Google People contactGroups people:batchGet API
  slug: open-google-people-people-batchget-api
- collection_type: open
  name: Google People contactGroups people:createContact API
  slug: open-google-people-people-createcontact-api
- collection_type: open
  name: Google People contactGroups people:searchContacts API
  slug: open-google-people-people-searchcontacts-api
- collection_type: open
  name: Google People API
  slug: open-openapi
common:
- group: operate
  title: ''
  type: Support
  url: https://developers.google.com/people/v1/support
- group: design
  href: https://artifacts.apis.io/google-people/rules/google-people-rules.yml
  title: ''
  type: Spectral
  url: rules/google-people-rules.yml
- group: design
  href: https://artifacts.apis.io/google-people/rules/google-people-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-people-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-people/json-ld/google-people-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-people-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-people/vocabulary/google-people-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-people-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-people/data-model/google-people-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-people-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-people/conventions/google-people-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-people-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-people/lifecycle/google-people-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-people-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/google-people/errors/google-people-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-people-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-people/conformance/google-people-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-people-conformance.yml
- group: agent
  href: https://artifacts.apis.io/google-people/llms/google-people-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-people-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-people/well-known/google-people-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-people-security.txt
- group: agent
  href: https://artifacts.apis.io/google-people/well-known/google-people-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-people-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-people/hosts/google-people-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-people-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-people/packages/google-people-packages.yml
  title: ''
  type: SDKs
  url: packages/google-people-packages.yml
- group: build
  href: https://artifacts.apis.io/google-people/packages/google-people-packages.yml
  title: ''
  type: Packages
  url: packages/google-people-packages.yml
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
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S2117149062:1794458144127375
- group: commercial
  href: https://artifacts.apis.io/google-people/plans/google-people-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-people-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-people/rate-limits/google-people-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-people-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-people/finops/google-people-finops.yml
  title: ''
  type: FinOps
  url: finops/google-people-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-people/overview
- group: agent
  href: https://artifacts.apis.io/google-people/agentic-access/google-people-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-people-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-people/security/google-people-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-people-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-people/security/google-people-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-people-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/google-people/authentication/google-people-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-people-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-people/scopes/google-people-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-people-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleapis
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/people
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/people/v1/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/people
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/people/v1/how-tos/authorizing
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
  url: https://status.cloud.google.com/
- group: design
  href: https://artifacts.apis.io/google-people/json-ld/context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/context.jsonld
- group: commercial
  href: https://artifacts.apis.io/google-people/terms/google-people-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-people-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-people/privacy/google-people-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-people-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-people/eligibility/google-people-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-people-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-people/ai-preferences/google-people-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-people-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/google-people/data-license/google-people-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/google-people-data-license.yml
created: '2026-03-13'
description: The Google People API provides access to information about profiles and contacts. It enables reading and managing the authenticated user's contacts, contact groups, and profile information across Google services.
finops:
- has_sources: false
  method: generated
  name: Google People Finops
  primary_unit: request
  service_category: API
  slug: google-people-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-people.png
json_schemas:
- name: Google People Person
  property_count: 11
  slug: Person
- name: CopyOtherContactToMyContactsGroupRequest
  property_count: 3
  slug: google-people-copy-other-contact-to-my-contacts-group-request
- name: ListOtherContactsResponse
  property_count: 4
  slug: google-people-list-other-contacts-response
- name: Person
  property_count: 38
  slug: google-people-person
- name: SearchResponse
  property_count: 1
  slug: google-people-search-response
jsonld:
- class_count: 19
  name: context Context
  property_count: 0
  slug: context
- class_count: 72
  name: Google People Context
  property_count: 153
  slug: google-people-context
layout: provider
modified: '2026-09-16'
name: Google People
nav: Providers
network: true
overview: 'Google People publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Other Contacts API, Contact Groups API, and 1 more. Tagged areas include Address Book, Contacts, Google, People, and Profiles.


  The Google People catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google People''s developer surface includes support, sandbox, authentication, developer portal, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Google People Plans Pricing
  plan_count: 3
  slug: google-people-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Google People Rate Limits
  slug: google-people-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google People — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-people-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Google People API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: google-people-rules
scopes:
- name: Google People Scopes
  scope_count: 12
  slug: google-people-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: strong
  composite: 60.5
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
    base: 57.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.45
  coverage:
    artifact_dirs: 42
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 57.0
    discoverability: 83.9
    operational_transparency: 35.7
  previous_composite: 60.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: unknown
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
screenshot: https://apis.io/screenshots/google-people/google-people-2026-06-20T182221.png
security:
- kind: authentication
  name: Google People Authentication
  slug: google-people-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google People Domain Security
  slug: google-people-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google People Vulnerability Disclosure
  slug: google-people-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-people
tags:
- Address Book
- Contacts
- Google
- People
- Profiles
website: https://www.google.com/
---
