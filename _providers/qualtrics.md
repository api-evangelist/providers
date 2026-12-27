---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Qualtrics Agentic Access
  operation_count: 22
  slug: qualtrics-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 3
apis:
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The automations API from Qualtrics — 1 operation(s) for automations.
  name: Qualtrics Automations API
  phrasing_intents:
  - id: getAutomations
    intent: List automation directories
    question: Which automations have directories set up for file storage?
  phrasing_ops: 1
  slug: qualtrics-automations-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The Directories API from Qualtrics — 1 operation(s) for directories.
  name: Qualtrics Directories API
  phrasing_intents:
  - id: Createcontactinmailinglist
    intent: Add a contact to a mailing list
    question: How do I add a new contact to a mailing list?
  phrasing_ops: 1
  slug: qualtrics-directories-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The Distributions API from Qualtrics — 2 operation(s) for distributions.
  name: Qualtrics Distributions API
  phrasing_intents:
  - id: Getdistributions
    intent: List distribution links for a survey
    question: Which distribution links exist for a survey?
  - id: Generatedistributionlinks
    intent: Generate distribution links for a survey
    question: How do I generate new distribution links for a survey?
  - id: Retrievedistributionlinks
    intent: Get the links of a distribution
    question: What are the links of a distribution?
  phrasing_ops: 3
  slug: qualtrics-distributions-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The file API from Qualtrics — 3 operation(s) for file.
  name: Qualtrics File API
  phrasing_intents:
  - id: createFile
    intent: Upload a file for an automation
    question: How do I upload a file so an automation can use it?
  - id: getFile
    intent: Get an automation file's metadata
    question: What metadata is stored for an automation file?
  - id: deleteFile
    intent: Delete an automation file
    question: How do I remove a file an automation no longer needs?
  - id: getFileContent
    intent: Download an automation file's content
    question: How do I download the actual content of an automation file?
  phrasing_ops: 4
  slug: qualtrics-file-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The files API from Qualtrics — 1 operation(s) for files.
  name: Qualtrics Files API
  phrasing_intents:
  - id: getFiles
    intent: List files for an automation
    question: Which files are available to an automation?
  phrasing_ops: 1
  slug: qualtrics-files-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The Survey Definitions API from Qualtrics — 2 operation(s) for survey definitions.
  name: Qualtrics Survey Definitions API
  phrasing_intents:
  - id: Getsurveys
    intent: Get a survey definition by ID
    question: How do I fetch the definition of a survey by its ID?
  - id: GetSurvey
    intent: Get a survey definition
    question: How do I get the definition of one survey by its ID?
  phrasing_ops: 2
  slug: qualtrics-survey-definitions-api
- baseURL: https://yourdatacenterid.qualtrics.com/API/v3/
  baseurl_source: declared
  description: The Event Subscriptions API from Qualtrics — 3 operation(s) for event subscriptions.
  name: Qualtrics Event Subscriptions API
  phrasing_intents:
  - id: webhook-trigger
    intent: Subscribe to response events
    question: How do I get notified when a survey response comes in?
  - id: WebhookDelete
    intent: Remove a response event subscription
    question: How do I stop receiving response event notifications?
  - id: Geteventsubscriptions
    intent: Get a response event subscription
    question: What URL and settings does my response event subscription use?
  - id: GetEventSubscriptions
    intent: Get an event subscription
    question: How do I look up one event subscription by its ID?
  phrasing_ops: 4
  slug: qualtrics-event-subscriptions-api
artifact_total: 33
collections:
- collection_type: open
  name: Qualtrics automations API
  slug: open-qualtrics-automations-api
- collection_type: open
  name: Qualtrics automations Directories API
  slug: open-qualtrics-directories-api
- collection_type: open
  name: Qualtrics automations Distributions API
  slug: open-qualtrics-distributions-api
- collection_type: open
  name: Qualtrics automations Eventsubscriptions API
  slug: open-qualtrics-eventsubscriptions-api
- collection_type: open
  name: Qualtrics automations file API
  slug: open-qualtrics-file-api
- collection_type: open
  name: Qualtrics automations files API
  slug: open-qualtrics-files-api
- collection_type: open
  name: Qualtrics automations Survey Definitions API
  slug: open-qualtrics-survey-definitions-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/qualtrics/overview
- group: other
  href: https://artifacts.apis.io/qualtrics/capabilities/qualtrics-capability-edges.yml
  title: Qualtrics Business Capability Map
  type: CapabilityMap
  url: capabilities/qualtrics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/qualtrics/agentic-access/qualtrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qualtrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/qualtrics/security/qualtrics-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qualtrics-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qualtrics/security/qualtrics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qualtrics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qualtrics/security/qualtrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualtrics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/qualtrics/authentication/qualtrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qualtrics-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.qualtrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.qualtrics.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/qualtrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/qualtrics
- group: company
  title: ''
  type: Blog
  url: https://www.qualtrics.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qualtrics.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.qualtrics.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/Qualtrics
- group: commercial
  href: https://artifacts.apis.io/qualtrics/plans/qualtrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qualtrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qualtrics/rate-limits/qualtrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qualtrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/qualtrics/finops/qualtrics-finops.yml
  title: ''
  type: FinOps
  url: finops/qualtrics-finops.yml
- group: other
  href: https://artifacts.apis.io/qualtrics/compliance/qualtrics-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qualtrics-compliance.yml
created: '2026-06-13'
description: Qualtrics is an experience management platform providing REST APIs for managing surveys, accessing response data, distributing surveys, managing contacts, and automating XM programs at scale. The Qualtrics v3 API enables developers to automate repetitive processes, integrate data across systems, and build custom extensions for customer, employee, product, and brand experience programs.
examples:
- key_count: 8
  name: Qualtrics Api Examples
  slug: qualtrics-api-examples
finops:
- has_sources: true
  method: derived
  name: Qualtrics Finops
  primary_unit: ''
  service_category: ''
  slug: qualtrics-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qualtrics.png
json_schemas:
- name: CreateContactInMailingList
  property_count: 4
  slug: createcontactinmailinglist
- name: CreateDistributionLinks
  property_count: 6
  slug: createdistributionlinks
- name: DistributionsResponse
  property_count: 2
  slug: distributionsresponse
- name: EventSubscriptionHookSchema
  property_count: 3
  slug: eventsubscriptionhookschema
- name: EventSubscriptionsResponse
  property_count: 2
  slug: eventsubscriptionsresponse
- name: RetrieveDistributionLinksResponse
  property_count: 2
  slug: retrievedistributionlinksresponse
- name: SubscribeToEventBody
  property_count: 3
  slug: subscribetoeventbody
- name: SurveyResponse
  property_count: 1
  slug: surveyresponse
jsonld:
- class_count: 14
  name: Qualtrics Api Context
  property_count: 24
  slug: qualtrics-api-context
layout: provider
modified: '2026-06-13'
name: Qualtrics
nav: Providers
network: true
overview: 'Qualtrics publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Automations API, Directories API, Distributions API, and 4 more. Tagged areas include Experience Management, Surveys, Customer Experience, Employee Experience, and Market Research.


  The Qualtrics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qualtrics'' developer surface includes authentication, documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: Qualtrics Plans Pricing
  plan_count: 3
  slug: qualtrics-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 3
  name: Qualtrics Rate Limits
  slug: qualtrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Qualtrics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: qualtrics-jsonschema-spectral-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.15
  coverage:
    artifact_dirs: 26
    catalog_earned: 82.8
    catalog_earned_first_party: 12.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 23.5
    contract_quality: 67.9
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 35.7
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qualtrics/qualtrics-2026-06-20T192401.png
security:
- kind: authentication
  name: Qualtrics Authentication
  slug: qualtrics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qualtrics Domain Security
  slug: qualtrics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Qualtrics Vulnerability Disclosure
  slug: qualtrics-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Qualtrics Trust Center
  slug: qualtrics-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, FedRAMP, GDPR
slug: qualtrics
tags:
- Experience Management
- Surveys
- Customer Experience
- Employee Experience
- Market Research
- XM
- REST API
website: https://www.qualtrics.com/
---
