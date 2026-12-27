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
  - rate-limits
  - security
  - sandbox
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Salv Agentic Access
  operation_count: 36
  slug: salv-agentic-access
  summary_line: 36 operations · 19 acting
api_count: 1
apis:
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: The alert API from Salv — 1 operation(s) for alert.
  name: Salv Alert API
  phrasing_intents:
  - id: getAlert
    intent: Get a transaction monitoring alert
    question: How do I look up a transaction monitoring alert by ID?
  phrasing_ops: 1
  slug: salv-alert-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Salv has multiple properties that are associated with individual alerts and influence alert management process based on their assignment. Using the initial alert ID and TYPE that are generated after d
  name: Salv Alerts API
  phrasing_intents:
  - id: publicUpdateAlertStatus
    intent: Update an alert's status
    question: How do I mark an alert as reviewed or dismissed?
  phrasing_ops: 1
  slug: salv-alerts-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: 'This section contains all operations managing the state of persons and transactions. There are three endpoints for creating or modifying a person, make sure to choose the right one for your task: * [C'
  name: Salv Aml API
  phrasing_intents:
  - id: addPersonV2
    intent: Create a person (v2)
    question: How do I create a person record with the v2 API?
  - id: findAllPersons
    intent: Search all persons (v2)
    question: How do I search every person in the v2 database?
  - id: patchPersonV2
    intent: Partially update a person (v2)
    question: How do I change just a company name on a person with the v2 API?
  - id: updatePersonV2
    intent: Replace a person's attributes (v2)
    question: How do I overwrite a person's attributes with the v2 API?
  - id: findAllPersonsDeprecated
    intent: List persons (v1, deprecated)
    question: How do I list persons with the older v1 API?
  - id: addPerson
    intent: Create a person (v1, deprecated)
    question: How do I create a person with the older v1 API?
  - id: findPersonById
    intent: Fetch a person (v1)
    question: How do I look up a single person by ID with the v1 API?
  - id: updatePerson
    intent: Patch a person (v1, deprecated)
    question: How do I partially update a person with the older v1 API?
  phrasing_ops: 13
  slug: salv-aml-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: 'Endpoints to add, update, delete and get custom list records. Custom Lists can be used in two ways: - Custom Lists can be used to screen persons and transactions against them in the same way it works '
  name: Salv Custom List Record API
  phrasing_intents:
  - id: getRecords
    intent: List records on a custom list
    question: What records are on a custom list?
  - id: addRecord
    intent: Add a record to a custom list
    question: How do I add a name to a custom list?
  - id: getRecord
    intent: Get one record on a custom list
    question: What are the details of a single record on a custom list?
  - id: updateRecord
    intent: Update a record on a custom list
    question: How do I edit an existing record on a custom list?
  - id: deleteRecord
    intent: Archive a record on a custom list
    question: How do I archive a record from a custom list?
  phrasing_ops: 5
  slug: salv-custom-list-record-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Custom list usable fields can be used in [Screening search](#tag/screening-searches/operation/search)
  name: Salv Custom List Usable Field Public API
  phrasing_intents:
  - id: getListScreeningFields
    intent: List screening fields of a custom list
    question: Which screening fields can I use on a custom list?
  phrasing_ops: 1
  slug: salv-custom-list-usable-field-public-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: '## Steps to upload data using CSV 1. Format the csv file and add all the mandatory data fields indicated in the [User Manual](https://help.salv.com/en/articles/154650-data-overview) 2. Upload the [csv'
  name: Salv Data Upload API
  phrasing_intents:
  - id: uploadData
    intent: Upload a CSV of people, relations or transactions
    question: How do I upload a CSV of people or transaction data to Salv?
  - id: getDataUploadStatus
    intent: Check the status of a data upload
    question: Has my CSV upload finished processing?
  phrasing_ops: 2
  slug: salv-data-upload-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Manual alerts allow compliance officers to create alerts manually for persons or transactions that require investigation outside of automated monitoring and screening processes. These alerts can be us
  name: Salv Manual Alerts API
  phrasing_intents:
  - id: createManualAlert
    intent: Create a manual alert
    question: How do I raise a manual alert on a person or transaction?
  - id: updateManualAlert
    intent: Update a manual alert
    question: Can I change the status of a manual alert?
  phrasing_ops: 2
  slug: salv-manual-alerts-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: 'Person & Transaction monitoring. Real-time (ONLINE) scenarios should be used when an alert created by the scenario should block the transaction. [Example: Real-time (pre-processing) transaction monito'
  name: Salv Monitoring Checks API
  phrasing_intents:
  - id: runPersonMonitoringChecks
    intent: Run real-time monitoring checks on a person
    question: How do I run real-time monitoring checks on a person?
  - id: runTransactionMonitoringChecks
    intent: Run real-time monitoring checks on a transaction
    question: How do I run real-time monitoring checks on a transaction?
  phrasing_ops: 2
  slug: salv-monitoring-checks-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: The note API from Salv — 1 operation(s) for note.
  name: Salv Note API
  phrasing_intents:
  - id: addPersonNote
    intent: Add a note to a person
    question: How do I add a note to a person's profile?
  phrasing_ops: 1
  slug: salv-note-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Risks levels are assigned to persons according to configured risk rules. It is up to client how to interpret each particular level. Risk rules are configured in Salv UI. Person risk is scored every ti
  name: Salv Risk API
  phrasing_intents:
  - id: getPersonRisks
    intent: Get a person's risk factors
    question: What risk factors are on file for a person?
  phrasing_ops: 1
  slug: salv-risk-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Screening alert is created when a particular field of a particular person matches against one of the screening lists. Screening alert has a list of hits, each of which represent one matched record fro
  name: Salv Screening Alerts API
  phrasing_intents:
  - id: getScreeningAlertHits
    intent: List hits for a screening alert
    question: Which watchlist hits triggered a particular screening alert?
  phrasing_ops: 1
  slug: salv-screening-alerts-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Screening checks for transaction and person.
  name: Salv Screening Checks API
  phrasing_intents:
  - id: checkTransaction
    intent: Screen a transaction for sanctions
    question: Can I screen a transaction for sanctions and PEP matches?
  - id: checkPerson
    intent: Screen a person for sanctions
    question: Can I screen a person against sanctions and PEP lists?
  phrasing_ops: 2
  slug: salv-screening-checks-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Screening selectors can be used in screening search. These can be used in [Screening search](#tag/screening-searches/operation/search)
  name: Salv Screening List Groups API
  phrasing_intents:
  - id: findCustomListSelectorGroups
    intent: List screening list groups
    question: Which screening list groups are active for my organisation?
  phrasing_ops: 1
  slug: salv-screening-list-groups-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Screening search can be used to check any name against screening lists without first uploading a person or a transaction.
  name: Salv Screening Searches API
  phrasing_intents:
  - id: search
    intent: Screen a name against sanctions lists
    question: Does this person match anyone on sanctions lists?
  phrasing_ops: 1
  slug: salv-screening-searches-api
- baseURL: https://app.salv.com/api
  baseurl_source: declared
  description: Endpoints to check if given entity has anything unresolved
  name: Salv Unresolved Alerts API
  phrasing_intents:
  - id: hasUnresolvedPersonAlerts
    intent: Check a person for unresolved alerts
    question: Does this person have any unresolved monitoring or screening alerts?
  - id: hasUnresolvedTransactionAlerts
    intent: Check a transaction for unresolved alerts
    question: Does this transaction have any unresolved monitoring or screening alerts?
  phrasing_ops: 2
  slug: salv-unresolved-alerts-api
artifact_total: 41
asyncapis:
- description: ''
  name: Salv Webhooks
  slug: salv-webhooks
collections:
- collection_type: open
  name: Salv AML alert API
  slug: open-salv-alert-api
- collection_type: open
  name: Salv AML alert alerts API
  slug: open-salv-alerts-api
- collection_type: open
  name: Salv alert aml API
  slug: open-salv-aml-api
- collection_type: open
  name: Salv AML alert custom-list-record API
  slug: open-salv-custom-list-record-api
- collection_type: open
  name: Salv AML alert custom-list-usable-field-public API
  slug: open-salv-custom-list-usable-field-public-api
- collection_type: open
  name: Salv AML alert data-upload API
  slug: open-salv-data-upload-api
- collection_type: open
  name: Salv AML alert manual-alerts API
  slug: open-salv-manual-alerts-api
- collection_type: open
  name: Salv AML alert monitoring-checks API
  slug: open-salv-monitoring-checks-api
- collection_type: open
  name: Salv AML alert note API
  slug: open-salv-note-api
- collection_type: open
  name: Salv AML alert risk API
  slug: open-salv-risk-api
- collection_type: open
  name: Salv AML alert screening-alerts API
  slug: open-salv-screening-alerts-api
- collection_type: open
  name: Salv AML alert screening-checks API
  slug: open-salv-screening-checks-api
- collection_type: open
  name: Salv AML alert screening-list-groups API
  slug: open-salv-screening-list-groups-api
- collection_type: open
  name: Salv AML alert screening-searches API
  slug: open-salv-screening-searches-api
- collection_type: open
  name: Salv AML alert unresolved-alerts API
  slug: open-salv-unresolved-alerts-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://salv.com/feed
- group: other
  href: https://artifacts.apis.io/salv/capabilities/salv-capability-edges.yml
  title: Salv Business Capability Map
  type: CapabilityMap
  url: capabilities/salv-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/salv/overlays/salv-aml-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/salv-aml-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.salv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.salv.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.salv.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.salv.com/
- group: company
  title: ''
  type: Blog
  url: https://salv.com/blog/
- group: operate
  title: ''
  type: Support
  url: mailto:support@salv.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://salv.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/salv/authentication/salv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salv-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salv/scopes/salv-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/salv-scopes.yml
- group: agent
  href: https://artifacts.apis.io/salv/mcp/salv-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/salv-mcp.yml
- group: agent
  href: https://artifacts.apis.io/salv/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/salv/llms/salv-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/salv-llms.txt
- group: agent
  href: https://artifacts.apis.io/salv/well-known/salv-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/salv-well-known.yml
- group: auth
  href: https://artifacts.apis.io/salv/well-known/salv-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/salv-security.txt
- group: design
  href: https://artifacts.apis.io/salv/asyncapi/salv-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/salv-webhooks.yml
- group: design
  href: https://artifacts.apis.io/salv/conventions/salv-conventions.yml
  title: ''
  type: Conventions
  url: conventions/salv-conventions.yml
- group: design
  href: https://artifacts.apis.io/salv/errors/salv-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salv-problem-types.yml
- group: design
  href: https://artifacts.apis.io/salv/data-model/salv-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salv-data-model.yml
- group: design
  href: https://artifacts.apis.io/salv/lifecycle/salv-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/salv-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/salv/lifecycle/salv-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/salv-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/salv/rate-limits/salv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/salv-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/salv/sandbox/salv-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/salv-sandbox.yml
- group: design
  href: https://artifacts.apis.io/salv/conformance/salv-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salv-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://salv.com/
- group: agent
  href: https://artifacts.apis.io/salv/agentic-access/salv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/salv/security/salv-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/salv-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://salv.com/bug-bounty/
- group: auth
  href: https://artifacts.apis.io/salv/security/salv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salv-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://salv.com
- group: other
  href: https://artifacts.apis.io/salv/privacy/salv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salv/compliance/salv-compliance.yml
  title: ''
  type: Attestations
  url: compliance/salv-compliance.yml
created: '2026-07-17'
description: Salv is an Estonian financial-crime prevention (FinCrime) SaaS platform used by banks, fintechs, and payment service providers to detect money laundering and prevent fraud. Its products include Salv Screening (sanctions, PEP/RCA and adverse-media screening), Salv Monitoring (real-time and post-event transaction monitoring), Salv Risk Scoring, and Salv Bridge (collaborative intelligence sharing). The Salv AML API (OpenAPI 3.0.3, OAuth2 client-credentials, scope `aml`) exposes 36 operations across persons, transactions, monitoring, screening, risk, alerts, custom lists, and bulk data upload, with a webhook surface for alert and status events. Salv is ISO/IEC 27001:2022 certified and SOC 2 Type 2 compliant.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/salv.png
layout: provider
modified: '2026-10-06'
name: Salv
nav: Providers
network: true
overview: 'Salv publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Alert API, Alerts API, Aml API, and 12 more. Tagged areas include Company, AML, Financial Crime, Compliance, and RegTech.


  The Salv catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Salv''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, sandbox, and 27 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 1
  name: Salv Rate Limits
  slug: salv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Salv API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 4
    warn: 3
  slug: salv-rules
scopes:
- name: Salv Scopes
  scope_count: 1
  slug: salv-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: developing
  composite: 44.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 15.1
      score: 42.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.21
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 31.8
    contract_quality: 56.0
    developer_ergonomics: 27.3
    discoverability: 73.2
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 44.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/salv/salv-2026-08-17T081716.png
security:
- kind: authentication
  name: Salv Authentication
  slug: salv-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Salv Domain Security
  slug: salv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Salv Vulnerability Disclosure
  slug: salv-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Manage a custom screening list
  slug: salv-manage-custom-list
  url: https://artifacts.apis.io/salv/skills/salv-manage-custom-list.md
- name: Monitor a transaction and handle the alert
  slug: salv-monitor-transaction
  url: https://artifacts.apis.io/salv/skills/salv-monitor-transaction.md
- name: Screen a person against sanctions, PEP and adverse-media lists
  slug: salv-screen-person
  url: https://artifacts.apis.io/salv/skills/salv-screen-person.md
slug: salv
tags:
- Company
- AML
- Financial Crime
- Compliance
- RegTech
- Sanctions Screening
- Transaction Monitoring
- Fraud Prevention
website: http://salv.com
---
