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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: deployed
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 34.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Browser-side JavaScript API for the Osano Consent Management Platform, loaded from cmp.osano.com. Exposes functions (showDialog, showDrawer, getConsent, ready, addEventListener), properties (consentMo
  name: Osano CMP JavaScript API
  slug: osano-cmp-javascript-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: The cmp API from Osano — 6 operation(s) for cmp.
  name: Osano Cmp API
  phrasing_intents:
  - id: getConfigs
    intent: List cookie consent configurations
    question: Which cookie consent configurations exist for my domains?
  - id: createConfig
    intent: Create a cookie consent configuration
    question: How do I create a new cookie consent configuration for my domains?
  - id: getAuditLog
    intent: Query the cookie consent audit log
    question: What changes have been made to my cookie consent configurations?
  - id: getConfig
    intent: Get a cookie consent configuration
    question: What does one cookie consent configuration contain?
  - id: updateConfig
    intent: Update a cookie consent configuration
    question: How do I change the domains on an existing cookie consent configuration?
  - id: publishConfig
    intent: Publish a cookie consent configuration
    question: How do I publish a cookie consent configuration so it starts blocking cookies?
  - id: getTattles
    intent: List cookie discoveries for a configuration
    question: Which cookies and scripts did my consent configuration discover?
  - id: getRules
    intent: List rules for a cookie consent configuration
    question: What rules are applied to a cookie consent configuration?
  phrasing_ops: 8
  slug: osano-cmp-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: The cmpRules API from Osano — 2 operation(s) for cmprules.
  name: Osano Cmp Rules API
  phrasing_intents:
  - id: createRules
    intent: Create cookie consent rules
    question: How do I block cookies from a script or iframe?
  - id: updateRule
    intent: Update a cookie consent rule
    question: How do I edit an existing cookie consent rule?
  - id: deleteRule
    intent: Delete a cookie consent rule
    question: How do I remove a cookie consent rule?
  phrasing_ops: 3
  slug: osano-cmprules-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Collections API from Osano — 2 operation(s) for collections.
  name: Osano Collections API
  phrasing_intents:
  - id: getV2Collections
    intent: List privacy protocol collections
    question: What privacy protocols apply to my users in a given jurisdiction?
  - id: getV2CollectionsByCollectionId
    intent: Get one privacy protocol collection
    question: How do I fetch a single privacy protocol collection by id?
  phrasing_ops: 2
  slug: osano-collections-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Config API from Osano — 1 operation(s) for config.
  name: Osano Config API
  phrasing_intents:
  - id: getV2Config
    intent: Get the Unified Consent config
    question: What is the current Unified Consent configuration?
  phrasing_ops: 1
  slug: osano-config-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: The connectors API from Osano — 1 operation(s) for connectors.
  name: Osano Connectors API
  phrasing_intents:
  - id: getConnectors
    intent: List data discovery connectors
    question: Which SaaS and on-prem connectors can I discover data for?
  phrasing_ops: 1
  slug: osano-connectors-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Consent Profiles API from Osano — 1 operation(s) for consent profiles.
  name: Osano Consent Profiles API
  phrasing_intents:
  - id: getV2ConsentProfilesByHashedSubjectId
    intent: Get a subject's consent profile
    question: What does a visitor consent to across my sites?
  phrasing_ops: 1
  slug: osano-consent-profiles-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Consents API from Osano — 4 operation(s) for consents.
  name: Osano Consents API
  phrasing_intents:
  - id: getV2ConsentsUnifiedBySubjectRef
    intent: Get a subject's unified consent
    question: What does a subject's unified consent look like across all configurations?
  - id: getV2ConsentsCheckBySubjectId
    intent: Check whether a subject has consented
    question: Has a given subject already given consent in a configuration?
  - id: postV2Consents
    intent: Record a subject's consent actions
    question: How do I record a subject's consent actions for a configuration?
  - id: postV2ConsentsGpc
    intent: Record a Global Privacy Control consent
    question: How do I record a Global Privacy Control consent?
  phrasing_ops: 4
  slug: osano-consents-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: The customerInsights API from Osano — 1 operation(s) for customerinsights.
  name: Osano Customer Insights API
  phrasing_intents:
  - id: getCustomerInsights
    intent: Get a customer's entitlements and spotlight metrics
    question: What entitlements and spotlight metrics does a customer have?
  phrasing_ops: 1
  slug: osano-customerinsights-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: Manage subject rights requests and data subject access requests
  name: Osano Dsar API
  phrasing_intents:
  - id: getRequestTypes
    intent: List subject rights request types
    question: What subject rights request types exist under each privacy law?
  - id: getDsars
    intent: List subject rights requests
    question: Which subject rights requests are still pending verification?
  - id: createDsars
    intent: Create subject rights requests
    question: How do I submit a batch of subject rights requests through the API?
  - id: getDsar
    intent: Get a subject rights request
    question: What details are on a specific subject rights request?
  - id: updateDsar
    intent: Update a subject rights request
    question: How do I mark a subject rights request as completed?
  - id: updateIdentityFile
    intent: Upload an identity verification photo
    question: How do I upload a photo for identity verification on a DSAR?
  - id: getRequestSummaries
    intent: List summaries available for a DSAR
    question: Which data summaries are ready to send for a subject rights request?
  - id: getSummaryNotification
    intent: Check a DSAR summary package
    question: Has the summary package for a DSAR been sent yet?
  phrasing_ops: 10
  slug: osano-dsar-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: Manage action items for subject rights requests
  name: Osano Dsar Action Items API
  phrasing_intents:
  - id: getDsarActionItems
    intent: List subject rights action items
    question: What action items are left to complete for a data subject request?
  - id: getDsarActionItem
    intent: Get one subject rights action item
    question: What is the status of a specific action item?
  - id: updateDsarActionItem
    intent: Update a subject rights action item
    question: How do I assign someone to an action item?
  - id: getDsarSummariesByActionItem
    intent: List summary entries for an action item
    question: What summary entries have been attached to an action item?
  - id: addDsarSummary
    intent: Upload a summary to an action item
    question: How do I upload a summary file to an action item?
  - id: updateDsarSummary
    intent: Exclude a summary from an action item
    question: How do I mark a summary as excluded from an action item?
  - id: postActionItemActivityLog
    intent: Log an offline activity on an action item
    question: How do I record an offline note on a subject rights action item?
  phrasing_ops: 7
  slug: osano-dsaractionitems-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Sessions API from Osano — 1 operation(s) for sessions.
  name: Osano Sessions API
  phrasing_intents:
  - id: getV2SessionsBySessionId
    intent: Get a session by ID
    question: How do I look up a single session by its ID?
  phrasing_ops: 1
  slug: osano-sessions-api
- baseURL: https://api.osano.com
  baseurl_source: declared
  description: The subjectRightsPortal API from Osano — 2 operation(s) for subjectrightsportal.
  name: Osano Subject Rights Portal API
  phrasing_intents:
  - id: getPortalMessages
    intent: List messages on a subject rights request
    question: What messages have been sent to the data subject on a subject rights request?
  - id: postPortalMessage
    intent: Send a message to a data subject
    question: How do I send a message to the data subject on a subject rights request?
  - id: patchPortalMessage
    intent: Mark a portal message as read
    question: How do I mark a message on a subject rights request as read?
  phrasing_ops: 3
  slug: osano-subjectrightsportal-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Subjects API from Osano — 9 operation(s) for subjects.
  name: Osano Subjects API
  phrasing_intents:
  - id: getV2SubjectsBySubjectRef
    intent: Look up a subject by reference
    question: How do I find a subject when I only have their anonymous ID?
  - id: postV2SubjectsMerge
    intent: Merge an anonymous subject into a verified one
    question: How do I merge an anonymous visitor's consent into their verified account?
  - id: postV2SubjectsProfileVerify
    intent: Verify a subject's email profile
    question: How do I confirm a subject's email address?
  - id: postV2SubjectsProfileVerifySms
    intent: Verify a subject's phone profile by SMS
    question: How do I verify a subject's phone number with a text code?
  - id: getV2SubjectsByIdProfile
    intent: Get a subject's profile
    question: What profile details are stored for a subject?
  - id: postV2SubjectsSendCode
    intent: Send a verification email to a subject
    question: How do I send a verification email to a subject?
  - id: postV2SubjectsSendCodeSms
    intent: Send a verification text to a subject
    question: How do I send a verification text to a subject's phone?
  - id: postV2SubjectsProfileVerificationCode
    intent: Generate a profile verification code for an email
    question: How do I generate a verification code for a subject's profile?
  phrasing_ops: 9
  slug: osano-subjects-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  description: The Token API from Osano — 1 operation(s) for token.
  name: Osano Token API
  phrasing_intents:
  - id: postV2TokenCreate
    intent: Create a Unified Consent token
    question: How do I generate a token for a customer's consent?
  phrasing_ops: 1
  slug: osano-token-api
- baseURL: https://uc.api.osano.com
  baseurl_source: contract
  conformant_ops: 1
  description: The Unified Consent Core API API from Osano — 1 operation(s) for unified consent core api.
  name: Osano Unified Consent Core API
  phrasing_intents:
  - id: getRoot
    intent: Check the consent core health
    question: Is the unified consent core up?
  phrasing_ops: 1
  slug: osano-unified-consent-core-api-api
- baseURL: https://cmp.osano.com
  baseurl_source: declared
  description: Discover and manage data stores and personal data fields
  name: Osano Data Discovery API
  phrasing_intents:
  - id: getDataStores
    intent: List data stores
    question: Which data stores are set up for data mapping?
  - id: createDataStore
    intent: Create a data store
    question: How do I add a new data store for data mapping?
  - id: getDataStoreLabels
    intent: List labels applied to data stores
    question: What labels have been applied to my data stores?
  - id: getDataStoreById
    intent: Get a data store
    question: What are the details of one data store?
  - id: deleteDataStoreById
    intent: Deactivate a data store
    question: How do I stop a data store from being used in data mapping?
  - id: updateDataStoreById
    intent: Update a data store
    question: How do I change the owners or country of a data store?
  - id: updateDataStoreFields
    intent: Add personal data fields to a data store
    question: How do I add new personal data fields to a data store?
  - id: getDataStoreFields
    intent: List personal data fields in a data store
    question: Which personal data fields does a data store contain?
  phrasing_ops: 10
  slug: osano-data-discovery-api
artifact_total: 30
asyncapis:
- description: ''
  name: Osano Webhooks
  slug: osano-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.osano.com/articles/rss.xml
- group: other
  href: https://artifacts.apis.io/osano/capabilities/osano-capability-edges.yml
  title: Osano Business Capability Map
  type: CapabilityMap
  url: capabilities/osano-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/osano/overlays/osano-customer-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/osano-customer-rest-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/osano/overlays/osano-unified-consent-core-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/osano-unified-consent-core-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/osano/security/osano-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osano-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.osano.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.osano.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.osano.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.osano.com/customer-rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.osano.com/customer-rest-api/developer-api-doc
- group: operate
  title: ''
  type: Support
  url: https://docs.osano.com/en-US/osano/directories
- group: operate
  title: ''
  type: HelpCenter
  url: https://docs.osano.com/en-US/osano/directories
- group: company
  title: ''
  type: Blog
  url: https://www.osano.com/articles
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/osano
- group: commercial
  title: ''
  type: Pricing
  url: https://www.osano.com/plans
- group: start
  title: ''
  type: SignUp
  url: https://my.osano.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://osano.trusthub.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://osano.trusthub.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.osano.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.osano.com/
- group: build
  href: https://artifacts.apis.io/osano/packages/osano-packages.yml
  title: ''
  type: Packages
  url: packages/osano-packages.yml
- group: build
  href: https://artifacts.apis.io/osano/packages/osano-packages.yml
  title: ''
  type: SDKs
  url: packages/osano-packages.yml
- group: agent
  href: https://artifacts.apis.io/osano/well-known/osano-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/osano-well-known.yml
- group: agent
  href: https://artifacts.apis.io/osano/llms/osano-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osano-llms.txt
- group: design
  href: https://artifacts.apis.io/osano/conformance/osano-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osano-conformance.yml
- group: auth
  href: https://artifacts.apis.io/osano/security/osano-trust-center.yml
  title: ''
  type: Compliance
  url: security/osano-trust-center.yml
- group: design
  href: https://artifacts.apis.io/osano/errors/osano-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osano-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osano/lifecycle/osano-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osano-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/osano/lifecycle/osano-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/osano-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/osano/authentication/osano-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osano-authentication.yml
- group: design
  href: https://artifacts.apis.io/osano/conventions/osano-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osano-conventions.yml
- group: operate
  href: https://artifacts.apis.io/osano/changelog/osano-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/osano-changelog.yml
- group: design
  href: https://artifacts.apis.io/osano/components/osano-components.yml
  title: ''
  type: Components
  url: components/osano-components.yml
- group: design
  href: https://artifacts.apis.io/osano/data-model/osano-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osano-data-model.yml
- group: design
  href: https://artifacts.apis.io/osano/asyncapi/osano-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/osano-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/osano/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/osano/plans/osano-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osano-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/osano/rate-limits/osano-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osano-rate-limits.yml
- group: operate
  title: ''
  type: SLA
  url: https://osano.trusthub.com/sls
- group: other
  title: ''
  type: Subprocessors
  url: https://osano.trusthub.com/subprocessors
- group: other
  href: https://artifacts.apis.io/osano/compliance/osano-compliance.yml
  title: ''
  type: Attestations
  url: compliance/osano-compliance.yml
created: '2026-08-26'
description: Osano is a data privacy platform, founded in 2018 and headquartered in Austin, Texas, that helps organizations build and run privacy programs across consent management, subject rights (DSAR) automation, data mapping and discovery, privacy assessments, and vendor privacy risk management. It is a certified B Corporation and Public Benefit Corporation, and backs the platform with a "No Fines. No Penalties." guarantee covering GDPR, CPRA/CCPA and 95+ global privacy laws. Developers reach the platform through two public REST APIs — the Osano Customer REST API (api.osano.com) for cookie consent configurations, rules, audit logs, subject rights requests, action items and data discovery, and the Unified Consent Core API (uc.api.osano.com) for collecting, checking and merging consent for subjects across cookie and non-cookie touchpoints — plus a browser CMP JavaScript API, iOS/Android/React Native SDKs, a Unified Consent JS SDK, and outbound webhooks. Osano also operates OsanoBot, a
  compliance scanning crawler that authenticates itself with Web Bot Auth (RFC 9421 HTTP Message Signatures) and publishes its Ed25519 key directory publicly.
finops:
- has_sources: true
  method: derived
  name: Osano Finops
  primary_unit: subscription
  service_category: ''
  slug: osano-finops
  template: false
image: https://avatars.githubusercontent.com/u/40547146?v=4
layout: provider
modified: '2026-10-06'
name: Osano
nav: Providers
network: true
overview: 'Osano publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Cmp API, Cmp Rules API, Collections API, and 14 more. Tagged areas include Company, Privacy, Consent Management, Compliance, and GDPR.


  The Osano catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Osano''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 34 more developer resources.'
plans:
- name: Osano Plans Pricing
  plan_count: 3
  slug: osano-plans-pricing
- name: Osano Price Estimates
  plan_count: 0
  slug: osano-price-estimates
random_paper: 24
rate_limits:
- limit_count: 0
  name: Osano Rate Limits
  slug: osano-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Osano API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 5
    warn: 9
  slug: osano-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.48
  coverage:
    artifact_dirs: 34
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 55.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/osano/osano-2026-09-02T150857.png
security:
- kind: authentication
  name: Osano Authentication
  slug: osano-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Osano Domain Security
  slug: osano-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Osano Vulnerability Disclosure
  slug: osano-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Osano Trust Center
  slug: osano-trust-center
  summary_line: SOC 2, Enterprise audit package
skill_count: 3
skills:
- name: osano-handle-subject-rights-request
  slug: osano-handle-subject-rights-request
  url: https://artifacts.apis.io/osano/skills/osano-handle-subject-rights-request.md
- name: osano-manage-cookie-consent-configuration
  slug: osano-manage-cookie-consent-configuration
  url: https://artifacts.apis.io/osano/skills/osano-manage-cookie-consent-configuration.md
- name: osano-submit-and-check-unified-consent
  slug: osano-submit-and-check-unified-consent
  url: https://artifacts.apis.io/osano/skills/osano-submit-and-check-unified-consent.md
slug: osano
tags:
- Company
- Privacy
- Consent Management
- Compliance
- GDPR
- CCPA
- Cookie Consent
- Subject Rights
- Data Mapping
- Vendor Risk
- Privacy Assessments
- Governance Risk Compliance
website: https://www.osano.com/
---
