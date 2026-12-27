---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    agentic_commerce: platform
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: InsideTracker Agentic Access
  operation_count: 169
  slug: insidetracker-agentic-access
  summary_line: 169 operations · 69 acting
api_count: 1
apis:
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: 'Use this API to submit a user’s Apple HealthKit data to our platform. Your mobile app should request the required HealthKit permissions on device, collect the allowed data locally, and submit the raw '
  name: InsideTracker Apple HealthKit raw data submission API
  slug: insidetracker-apple-healthkit-raw-data-submission-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Biomarker Categories API from InsideTracker, for biomarker categories.
  name: InsideTracker Biomarker Categories API
  slug: insidetracker-biomarker-categories-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: 'This section of the API covers all operations related to blood test activation, processing, and results retrieval for InsideTracker customers. It includes: - Activating tests for customers, with detai'
  name: InsideTracker Blood Results API
  slug: insidetracker-blood-results-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: '## What This Flow Is For Use the Blood Result Upload (BRU) flow when your application needs to submit one or more blood result files for asynchronous processing on behalf of a customer. BRU supports t'
  name: InsideTracker BRU (Blood Result Upload) API
  slug: insidetracker-bru-blood-result-upload-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Customer account API from InsideTracker, for customer account.
  name: InsideTracker Customer account API
  slug: insidetracker-customer-account-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Customer OAuth2 API from InsideTracker, for customer oauth2.
  name: InsideTracker Customer OAuth2 API
  slug: insidetracker-customer-oauth2-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Customer Onboarding API from InsideTracker, for customer onboarding.
  name: InsideTracker Customer Onboarding API
  slug: insidetracker-customer-onboarding-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Customer Profile API from InsideTracker, for customer profile.
  name: InsideTracker Customer Profile API
  slug: insidetracker-customer-profile-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Goals API from InsideTracker, for goals.
  name: InsideTracker Goals API
  slug: insidetracker-goals-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Endpoints for the Health PROMs API.
  name: InsideTracker Health PROMs API
  slug: insidetracker-health-proms-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Partner operations for managing custom tag definitions.
  name: 'InsideTracker Health Tags: Master Data Management API'
  slug: insidetracker-health-tags-master-data-management-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: User operations for selecting tags for tracking and recording or reading tag check-ins.
  name: 'InsideTracker Health Tags: User Operations API'
  slug: insidetracker-health-tags-user-operations-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The InnerAge API from InsideTracker, for innerage.
  name: InsideTracker Inner Age API
  slug: insidetracker-innerage-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Inventory API from InsideTracker, for inventory.
  name: InsideTracker Inventory API
  slug: insidetracker-inventory-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The OAuth2 API from InsideTracker, for oauth2.
  name: InsideTracker O Auth2 API
  slug: insidetracker-oauth2-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Onboarding References API from InsideTracker, for onboarding references.
  name: InsideTracker Onboarding References API
  slug: insidetracker-onboarding-references-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Partner customers API from InsideTracker, for partner customers.
  name: InsideTracker Partner customers API
  slug: insidetracker-partner-customers-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Use this API to retrieve a connected user’s aggregated wearable and physio measurements for a given date range.
  name: InsideTracker Physio data API
  slug: insidetracker-physio-data-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Use this API to fetch the public reference data for physio markers and activity types supported by the wearables service.
  name: InsideTracker Physio references API
  slug: insidetracker-physio-references-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Plan API from InsideTracker, for plan.
  name: InsideTracker Plan API
  slug: insidetracker-plan-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Plan Check-in API from InsideTracker, for plan check-in.
  name: InsideTracker Plan Check-in API
  slug: insidetracker-plan-check-in-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Profile API from InsideTracker, for profile.
  name: InsideTracker Profile API
  slug: insidetracker-profile-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The ProTips API from InsideTracker, for protips.
  name: InsideTracker Pro Tips API
  slug: insidetracker-protips-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Recommendations API from InsideTracker, for recommendations.
  name: InsideTracker Recommendations API
  slug: insidetracker-recommendations-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The References API from InsideTracker, for references.
  name: InsideTracker References API
  slug: insidetracker-references-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Report Hub API from InsideTracker, for report hub.
  name: InsideTracker Report Hub API
  slug: insidetracker-report-hub-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: The Sandbox API from InsideTracker, for sandbox.
  name: InsideTracker Sandbox API
  slug: insidetracker-sandbox-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Use this API to connect a user’s wearable data source. At the moment, Apple HealthKit is the only supported provider, and the provider list is expected to expand over time.
  name: InsideTracker Wearables connect API
  slug: insidetracker-wearables-connect-api
- baseURL: https://api.sandbox.insidetracker.com
  baseurl_source: spec
  description: Events that InsideTracker sends to partner-configured webhook endpoints.
  name: InsideTracker Webhook Events API
  slug: insidetracker-webhook-events-api
artifact_total: 46
asyncapis:
- description: ''
  name: Insidetracker Webhooks
  slug: insidetracker-webhooks
common:
- group: other
  href: https://artifacts.apis.io/insidetracker/capabilities/insidetracker-capability-edges.yml
  title: InsideTracker Business Capability Map
  type: CapabilityMap
  url: capabilities/insidetracker-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/insidetracker/vendors/insidetracker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/insidetracker-vendors.yml
- group: agent
  href: https://artifacts.apis.io/insidetracker/agentic-access/insidetracker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/insidetracker-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/rules/insidetracker-rules.yml
  title: ''
  type: Spectral
  url: rules/insidetracker-rules.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/json-ld/insidetracker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/insidetracker-context.jsonld
- group: design
  href: https://artifacts.apis.io/insidetracker/vocabulary/insidetracker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/insidetracker-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/insidetracker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/asyncapi/insidetracker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/insidetracker-webhooks.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/data-model/insidetracker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/insidetracker-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.insidetracker.com/security
- group: auth
  href: https://artifacts.apis.io/insidetracker/authentication/insidetracker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/insidetracker-authentication.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/errors/insidetracker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/insidetracker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/insidetracker/conformance/insidetracker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/insidetracker-conformance.yml
- group: agent
  href: https://artifacts.apis.io/insidetracker/llms/insidetracker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/insidetracker-llms.txt
- group: agent
  href: https://artifacts.apis.io/insidetracker/well-known/insidetracker-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/insidetracker-well-known.yml
- group: other
  href: https://artifacts.apis.io/insidetracker/hosts/insidetracker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/insidetracker-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.insidetracker.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.insidetracker.com/en-US
- group: operate
  title: ''
  type: StatusPage
  url: https://status.insidetracker.com/
- group: auth
  title: ''
  type: Security
  url: https://www.insidetracker.com/security
- group: other
  title: ''
  type: Leadership
  url: https://www.insidetracker.com/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.insidetracker.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.insidetracker.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.insidetracker.com/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.insidetracker.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.insidetracker.com/reference/auth_tokenrequest
- group: auth
  href: https://artifacts.apis.io/insidetracker/security/insidetracker-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/insidetracker-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/insidetracker/security/insidetracker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insidetracker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insidetracker.com/
created: '2026-12-04'
description: InsideTracker provides personalized nutrition, fitness, and health recommendations based on blood biomarker analysis. Users submit a blood test, receive a detailed report with actionable insights, and can track progress through the platform’s dashboard and mobile app. The service combines scientific research with data-driven guidance to help individuals optimize wellness, performance, and longevity.
json_schemas:
- name: BloodResultExtendedResponse
  property_count: 38
  slug: insidetracker-blood-result-extended-response
- name: BloodTestResultResponse
  property_count: 9
  slug: insidetracker-blood-test-result-response
- name: BruCustomerProcess
  property_count: 10
  slug: insidetracker-bru-customer-process
- name: CreateCustomerForPartnerRequest
  property_count: 13
  slug: insidetracker-create-customer-for-partner-request
- name: Plan
  property_count: 10
  slug: insidetracker-plan
- name: ProTip
  property_count: 16
  slug: insidetracker-pro-tip
jsonld:
- class_count: 120
  name: Insidetracker Context
  property_count: 300
  slug: insidetracker-context
layout: provider
modified: '2026-12-04'
name: InsideTracker
nav: Providers
network: true
overview: 'InsideTracker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Apple HealthKit raw data submission API, Biomarker Categories API, Blood Results API, and 26 more. Tagged areas include Health, Nutrition, Fitness, Personalization, and Data Science.


  The InsideTracker catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  InsideTracker''s developer surface includes authentication, support, engineering blog, getting-started guide, documentation, API reference, and 23 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: InsideTracker API Rules
  rule_count: 53
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 14
  slug: insidetracker-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.37
      facet: regulatory
      mean: 12.1
      score: 21.2
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 48.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.08
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/insidetracker/insidetracker-2026-12-08T220721.png
security:
- kind: authentication
  name: InsideTracker Authentication
  slug: insidetracker-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: InsideTracker Domain Security
  slug: insidetracker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: InsideTracker Trust Center
  slug: insidetracker-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 4
skills:
- name: insidetracker-customer-onboarding
  slug: insidetracker-customer-onboarding
  url: https://artifacts.apis.io/insidetracker/skills/insidetracker-customer-onboarding.md
- name: insidetracker-manage-inventory-assignment
  slug: insidetracker-manage-inventory-assignment
  url: https://artifacts.apis.io/insidetracker/skills/insidetracker-manage-inventory-assignment.md
- name: insidetracker-partner-create-register-update-customers
  slug: insidetracker-partner-create-register-update-customers
  url: https://artifacts.apis.io/insidetracker/skills/insidetracker-partner-create-register-update-customers.md
- name: insidetracker-update-customer-email
  slug: insidetracker-update-customer-email
  url: https://artifacts.apis.io/insidetracker/skills/insidetracker-update-customer-email.md
slug: insidetracker
tags:
- Health
- Nutrition
- Fitness
- Personalization
- Data Science
website: https://www.insidetracker.com/
---
