---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Account management
  name: Sigma360 Account API
  phrasing_intents:
  - id: getAccountStatus
    intent: Check my Sigma360 account status
    question: Is my Sigma360 account active and ready to use?
  phrasing_ops: 1
  slug: sigma-ratings-account-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Informational endpoints
  name: Sigma360 Informational API
  phrasing_intents:
  - id: getInfoSources
    intent: List when data sources were last updated
    question: When did each data source last refresh?
  phrasing_ops: 1
  slug: sigma-ratings-informational-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Creating new 'My Entities'
  name: 'Sigma360 Monitoring: Entity Creation API'
  phrasing_intents:
  - id: postEntitiesCreate
    intent: Add one entity to monitoring
    question: How do I add a single entity to my monitored population?
  - id: postEntitiesCreateAssumeClean
    intent: Migrate pre-reviewed entities into Sigma360
    question: How do I import entities that have already been reviewed, skipping risk and alerts?
  - id: postEntitiesCreateEnqueue
    intent: Bulk add entities to monitoring
    question: How do I add many entities to monitoring at once?
  - id: getEntitiesCreateStatusByTaskID
    intent: Check a bulk entity creation task
    question: Has my bulk entity creation job finished?
  - id: postGroup
    intent: Create an entity group
    question: How do I create a new entity group?
  - id: getGroups
    intent: List entity groups
    question: Which entity groups exist under my account?
  phrasing_ops: 6
  slug: sigma-ratings-monitoring-entity-creation-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Browsing and retrieving monitored entities
  name: 'Sigma360 Monitoring: Entity Management API'
  phrasing_intents:
  - id: postAlerts
    intent: List open alerts
    question: What new risks have been seen since my last alert was closed?
  - id: postEntities
    intent: List monitored entities
    question: Which entities am I monitoring?
  - id: putEntitiesArchive
    intent: Archive entities from monitoring
    question: How do I stop monitoring certain entities without deleting them?
  - id: getEntitiesByTaskIdCurrentStateByTaskID
    intent: List entities created by a bulk task
    question: Which entities were created by a bulk entity creation task?
  - id: getEntityByEntityURN
    intent: Get an entity's current state
    question: What are the latest indicators, matches and profile for an entity?
  - id: postEntityByEntityURNNews
    intent: List an entity's Sigma News events
    question: What news events has Sigma seen for an entity?
  - id: postEntityByEntityURNProfileByMatches
    intent: Get an entity's profile match by match
    question: How do I see an entity's KYC and Facets information for each match?
  - id: getNewsEventByUuidArticleByHash
    intent: Read a news article referenced in an event
    question: How do I read the full body of a news article mentioned in an event?
  phrasing_ops: 8
  slug: sigma-ratings-monitoring-entity-management-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Retrieving monitoring history
  name: 'Sigma360 Monitoring: History API'
  phrasing_intents:
  - id: postEntitiesHistories
    intent: Stream all monitored entity history events
    question: How do I see every data change across all monitored entities in one stream?
  - id: postEntityByEntityURNHistory
    intent: List one entity's history events
    question: What changed on a specific entity over time?
  phrasing_ops: 2
  slug: sigma-ratings-monitoring-history-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Screening against Sigma360's risk data
  name: Sigma360 One-Off Screening API
  phrasing_intents:
  - id: postScreeningFullSingle
    intent: Screen a single person or company
    question: Can I screen one person in real time and get a summary of results?
  phrasing_ops: 1
  slug: sigma-ratings-one-off-screening-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: General utilities
  name: Sigma360 Utilities API
  phrasing_intents:
  - id: getUtilsSendWebhookTest"
    intent: Test a webhook connection
    question: How do I check that my webhook target is receiving messages?
  phrasing_ops: 1
  slug: sigma-ratings-utilities-api
- baseURL: https://api.sigma360.com/external/v2
  baseurl_source: declared
  description: Webhooks that notify you of important events
  name: Sigma360 Webhooks API
  slug: sigma-ratings-webhooks-api
artifact_total: 25
asyncapis:
- description: Event surface for Sigma360; webhook callbacks are delivered to your registered HTTPS endpoint when monitored entities change. Derived from the OpenAPI 3.1 webhooks object published at docs.sigma360.co
  name: Sigma360 Webhooks
  slug: sigma-ratings-webhooks-asyncapi
- description: ''
  name: Sigma Ratings Webhooks
  slug: sigma-ratings-webhooks
collections:
- collection_type: open
  name: Sigma360 Account API
  slug: open-sigma-ratings-account-api
- collection_type: open
  name: Sigma360 Account Informational API
  slug: open-sigma-ratings-informational-api
- collection_type: open
  name: 'Sigma360 Account Monitoring: Entity Creation API'
  slug: open-sigma-ratings-monitoring-entity-creation-api
- collection_type: open
  name: 'Sigma360 Account Monitoring: Entity Management API'
  slug: open-sigma-ratings-monitoring-entity-management-api
- collection_type: open
  name: 'Sigma360 Account Monitoring: History API'
  slug: open-sigma-ratings-monitoring-history-api
- collection_type: open
  name: Sigma360 Account One-Off Screening API
  slug: open-sigma-ratings-one-off-screening-api
- collection_type: open
  name: Sigma360 Account Utilities API
  slug: open-sigma-ratings-utilities-api
common:
- group: other
  href: https://artifacts.apis.io/sigma-ratings/capabilities/sigma-ratings-capability-edges.yml
  title: Sigma360 Business Capability Map
  type: CapabilityMap
  url: capabilities/sigma-ratings-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sigma360.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sigma360.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigma360.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sigma360.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sigma360.com/docs/user-guide/intro
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sigma360.com/docs/release-notes
- group: operate
  title: ''
  type: StatusPage
  url: https://sigma360status.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.sigma360.com/free-trial/
- group: start
  title: ''
  type: Login
  url: https://app.sigma360.com/
- group: operate
  title: ''
  type: Support
  url: mailto:support@sigma360.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigma360.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.sigma360.com/security-and-disclosure-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sigma360.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sigma360.com/
- group: auth
  href: https://artifacts.apis.io/sigma-ratings/authentication/sigma-ratings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigma-ratings-authentication.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/conventions/sigma-ratings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sigma-ratings-conventions.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/errors/sigma-ratings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sigma-ratings-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/data-model/sigma-ratings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sigma-ratings-data-model.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/lifecycle/sigma-ratings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sigma-ratings-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/conformance/sigma-ratings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sigma-ratings-conformance.yml
- group: other
  href: https://artifacts.apis.io/sigma-ratings/overlays/sigma-ratings-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sigma-ratings-openapi-overlay.yaml
- group: docs
  href: https://artifacts.apis.io/sigma-ratings/asyncapi/sigma-ratings-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sigma-ratings-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sigma-ratings/asyncapi/sigma-ratings-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sigma-ratings-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sigma-ratings/mcp/sigma-ratings-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sigma-ratings-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sigma-ratings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/sigma-ratings/llms/sigma-ratings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sigma-ratings-llms.txt
- group: auth
  href: https://artifacts.apis.io/sigma-ratings/security/sigma-ratings-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sigma-ratings-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sigma-ratings/security/sigma-ratings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigma-ratings-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sigma-ratings/privacy/sigma-ratings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sigma-ratings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sigma-ratings/compliance/sigma-ratings-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sigma-ratings-compliance.yml
created: '2026-07-17'
description: Sigma360 (formerly Sigma Ratings) is a financial-crime-compliance platform for sanctions and watchlist screening, AML investigations, adverse-media screening, enhanced due diligence, perpetual KYC, third-party risk management, country risk ratings, and counterparty credit-risk monitoring. Its REST API (OpenAPI 3.1, v2.0.1) lets you screen entities against risk data, enroll them for continuous monitoring, retrieve risk profiles and change history, and subscribe to webhook events — authenticated with an API key over https://api.sigma360.com/external/v2.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sigma-ratings.png
layout: provider
modified: '2026-07-21'
name: Sigma360
nav: Providers
network: true
overview: 'Sigma360 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Informational API, Monitoring: Entity Creation API, and 5 more. Tagged areas include Company, Compliance, Financial Crime, KYC, and AML.


  The Sigma360 catalog on APIs.io includes 2 event-driven AsyncAPI specifications and 1 Spectral governance ruleset.


  Sigma360''s developer surface includes documentation, API reference, getting-started guide, changelog, signup flow, support, authentication, and 24 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Sigma360 API Rules
  rule_count: 65
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 9
  slug: sigma-ratings-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 72.4
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 51.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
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
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sigma-ratings/sigma-ratings-2026-08-17T081849.png
security:
- kind: authentication
  name: Sigma360 Authentication
  slug: sigma-ratings-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sigma360 Domain Security
  slug: sigma-ratings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sigma360 Vulnerability Disclosure
  slug: sigma-ratings-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Sigma360 Trust Center
  slug: sigma-ratings-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 3
skills:
- name: Handle alerts and webhooks
  slug: sigma-ratings-handle-webhooks
  url: https://artifacts.apis.io/sigma-ratings/skills/sigma-ratings-handle-webhooks.md
- name: Create and monitor an entity
  slug: sigma-ratings-monitor-entity
  url: https://artifacts.apis.io/sigma-ratings/skills/sigma-ratings-monitor-entity.md
- name: Screen an entity against Sigma360 risk data
  slug: sigma-ratings-screen-entity
  url: https://artifacts.apis.io/sigma-ratings/skills/sigma-ratings-screen-entity.md
slug: sigma-ratings
tags:
- Company
- Compliance
- Financial Crime
- KYC
- AML
- Sanctions Screening
- Risk Intelligence
- RegTech
- Adverse Media
website: https://www.sigma360.com/
---
