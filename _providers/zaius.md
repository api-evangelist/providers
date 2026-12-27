---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    pagination_ratio: false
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 11
apis:
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Compliance API from Zaius — 7 operation(s) for compliance.
  name: Zaius Compliance API
  phrasing_intents:
  - id: gdpr-delete
    intent: Submit a GDPR data deletion request
    question: How do I honor a GDPR right-to-erasure request for a customer?
  - id: ccpa-delete
    intent: Submit a CCPA data deletion request
    question: How do I honor a CCPA deletion request for a customer?
  - id: ccpa-optout
    intent: Submit a CCPA opt-out request
    question: How do I honor a CCPA opt-out request for a customer?
  - id: lgpd-delete
    intent: Submit an LGPD data deletion request
    question: How do I honor a LGPD deletion request for a customer?
  - id: gdpr-status
    intent: Check a GDPR deletion request status
    question: Has my GDPR deletion request been processed?
  - id: ccpa-status
    intent: Check a CCPA deletion or opt-out request status
    question: Has my CCPA deletion or opt-out request been processed?
  - id: lgpd-status
    intent: Check an LGPD deletion request status
    question: Has my LGPD deletion request been processed?
  phrasing_ops: 7
  slug: zaius-compliance-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Consent API from Zaius — 2 operation(s) for consent.
  name: Zaius Consent API
  phrasing_intents:
  - id: update-consent
    intent: Update marketing consent for customers
    question: How do I update marketing consent for several customers at once?
  - id: get-consent
    intent: Get a customer's marketing consent
    question: Has a specific customer opted in to marketing emails?
  phrasing_ops: 2
  slug: zaius-consent-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The legacy Consent API is only available for the United States region. Migrate to the latest Update consent API.
  name: Zaius Consent (Legacy) API
  phrasing_intents:
  - id: consent-legacy
    intent: Update a customer's marketing consent
    question: How do I record that a customer opted in to marketing emails?
  phrasing_ops: 1
  slug: zaius-consent-legacy-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Customers API from Zaius — 1 operation(s) for customers.
  name: Zaius Customers API
  phrasing_intents:
  - id: get-customer-information
    intent: Look up a customer profile
    question: How do I find a customer by email or vuid?
  - id: createupdate-customers
    intent: Create or update a customer profile
    question: How do I create a new customer record?
  phrasing_ops: 2
  slug: zaius-customers-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Events API from Zaius — 1 operation(s) for events.
  name: Zaius Events API
  phrasing_intents:
  - id: upload-events
    intent: Upload customer events to ODP
    question: How do I send customer actions into Optimizely Data Platform?
  phrasing_ops: 1
  slug: zaius-events-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Exports API from Zaius — 4 operation(s) for exports.
  name: Zaius Exports API
  phrasing_intents:
  - id: export
    intent: Export objects and events data to S3
    question: How do I export my Optimizely objects and events data to an S3 bucket?
  - id: export_1
    intent: Export segment membership data to S3
    question: How do I export which users belong to which segments?
  - id: getExportJobStatus
    intent: Check an objects export job
    question: Has my objects export finished?
  - id: getSegmentExportJobStatus
    intent: Check a segment membership export job
    question: Is my segment membership export ready?
  phrasing_ops: 4
  slug: zaius-exports-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Fields schema API from Zaius — 2 operation(s) for fields schema.
  name: Zaius Fields schema API
  phrasing_intents:
  - id: create-field
    intent: Create a field on an object
    question: How do I add a new field to a custom object?
  - id: list-fields
    intent: List an object's fields
    question: What fields are defined on a Zaius object?
  - id: get-field
    intent: Get one field on an object
    question: What type and access are set on a single object field?
  phrasing_ops: 3
  slug: zaius-fields-schema-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Identifiers API from Zaius — 3 operation(s) for identifiers.
  name: Zaius Identifiers API
  phrasing_intents:
  - id: create-identifier
    intent: Create a user identifier field
    question: How do I add a new identifier field to Optimizely Data Platform for user resolution?
  - id: update-identifier-metadata
    intent: Update an existing identifier's metadata
    question: Can I change the metadata of an identifier I already created?
  - id: get-identifier-metadata
    intent: Get an identifier's metadata
    question: What merge confidence and messaging settings does an identifier field have?
  phrasing_ops: 3
  slug: zaius-identifiers-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Lists API from Zaius — 2 operation(s) for lists.
  name: Zaius Lists API
  phrasing_intents:
  - id: get-subscription-status
    intent: Check a customer's list subscription status
    question: Is a given email subscribed to an ODP list?
  - id: subscribeunsubscribe
    intent: Subscribe or unsubscribe a customer to an ODP list
    question: How do I unsubscribe a customer from an Optimizely Data Platform list?
  - id: get-lists
    intent: List all ODP lists
    question: What lists exist in my ODP account?
  - id: create-list
    intent: Create an ODP list
    question: How do I create a new list for segmenting customers?
  phrasing_ops: 4
  slug: zaius-lists-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Object schema API from Zaius — 2 operation(s) for object schema.
  name: Zaius Object schema API
  phrasing_intents:
  - id: create-object
    intent: Create a new object
    question: How do I define a new object type with its own fields and relations?
  - id: list-objects
    intent: List all objects in the account
    question: Which objects have I defined in Optimizely Data Platform?
  - id: get-object
    intent: Get an object's definition
    question: What fields and relations does a specific object have?
  phrasing_ops: 3
  slug: zaius-object-schema-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Objects API from Zaius — 1 operation(s) for objects.
  name: Zaius Objects API
  phrasing_intents:
  - id: update-object
    intent: Update an object's top-level fields
    question: Can I update the top-level summary fields of an object like Reviews without sending events?
  phrasing_ops: 1
  slug: zaius-objects-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Products API from Zaius — 1 operation(s) for products.
  name: Zaius Products API
  phrasing_intents:
  - id: update-products
    intent: Update product metadata
    question: How do I update product metadata when my inventory changes?
  phrasing_ops: 1
  slug: zaius-products-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Reachability API from Zaius — 2 operation(s) for reachability.
  name: Zaius Reachability API
  phrasing_intents:
  - id: update-reachability
    intent: Mark a messaging identifier as reachable or not
    question: How do I tell Zaius an email address is no longer reachable?
  - id: get-reachability
    intent: Check reachability of a messaging identifier
    question: Is a given email address still reachable?
  phrasing_ops: 2
  slug: zaius-reachability-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The RealtimeSegments API from Zaius — 3 operation(s) for realtimesegments.
  name: Zaius RealtimeSegments API
  phrasing_intents:
  - id: RealtimeSegments_ListSegments
    intent: List real-time segments
    question: Which real-time segments exist in my account?
  - id: RealtimeSegments_GetSegment
    intent: Get a real-time segment's schema
    question: What does the definition of a real-time segment look like?
  - id: RealtimeSegments_UninstallSegment
    intent: Delete a real-time segment
    question: How do I remove a segment I no longer use?
  - id: RealtimeSegments_CreateSegment
    intent: Create a new real-time segment
    question: How do I create a new segment for real-time targeting?
  - id: RealtimeSegments_InstallSegment
    intent: Update an existing real-time segment
    question: How do I change the definition of a segment that already exists?
  - id: RealtimeSegments_ValidateSegment
    intent: Validate a segment definition
    question: Can I check a segment definition before saving it?
  phrasing_ops: 6
  slug: zaius-realtimesegments-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Recommendations API from Zaius — 1 operation(s) for recommendations.
  name: Zaius Recommendations API
  phrasing_intents:
  - id: get-recommended-products
    intent: Get product recommendations for a customer
    question: What products should I recommend to a particular customer?
  phrasing_ops: 1
  slug: zaius-recommendations-api
- baseURL: https://api.us1.odp.optimizely.com/v3
  baseurl_source: declared
  description: The Relationships schema API from Zaius — 2 operation(s) for relationships schema.
  name: Zaius Relationships schema API
  phrasing_intents:
  - id: create-relationship
    intent: Create a relationship between objects
    question: How do I link two objects together in Optimizely Data Platform?
  - id: list-relations
    intent: List an object's relationships
    question: What relationships are defined on a given object?
  - id: get-relation
    intent: Get one object relationship
    question: What are the details of a single relation on an object?
  phrasing_ops: 3
  slug: zaius-relationships-schema-api
artifact_total: 43
collections:
- collection_type: open
  name: Advanced Compliance API
  slug: open-zaius-compliance-api
- collection_type: open
  name: Advanced Compliance Consent API
  slug: open-zaius-consent-api
- collection_type: open
  name: Advanced Compliance Consent (Legacy) API
  slug: open-zaius-consent-legacy-api
- collection_type: open
  name: Advanced Compliance Customers API
  slug: open-zaius-customers-api
- collection_type: open
  name: Advanced Compliance Events API
  slug: open-zaius-events-api
- collection_type: open
  name: Advanced Compliance Exports API
  slug: open-zaius-exports-api
- collection_type: open
  name: Advanced Compliance Fields schema API
  slug: open-zaius-fields-schema-api
- collection_type: open
  name: Advanced Compliance Identifiers API
  slug: open-zaius-identifiers-api
- collection_type: open
  name: Advanced Compliance Lists API
  slug: open-zaius-lists-api
- collection_type: open
  name: Advanced Compliance Object schema API
  slug: open-zaius-object-schema-api
- collection_type: open
  name: Advanced Compliance Objects API
  slug: open-zaius-objects-api
- collection_type: open
  name: Advanced Compliance Orders API
  slug: open-zaius-orders-api
- collection_type: open
  name: Advanced Compliance Products API
  slug: open-zaius-products-api
- collection_type: open
  name: Advanced Compliance Reachability API
  slug: open-zaius-reachability-api
- collection_type: open
  name: Advanced Compliance RealtimeSegments API
  slug: open-zaius-realtimesegments-api
- collection_type: open
  name: Advanced Compliance Recommendations API
  slug: open-zaius-recommendations-api
- collection_type: open
  name: Advanced Compliance Relationships schema API
  slug: open-zaius-relationships-schema-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zaius/overview
- group: other
  href: https://artifacts.apis.io/zaius/capabilities/zaius-capability-edges.yml
  title: Zaius Business Capability Map
  type: CapabilityMap
  url: capabilities/zaius-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.optimizely.com/products/data-platform
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.developers.optimizely.com/optimizely-data-platform/docs/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developers.optimizely.com/optimizely-data-platform/docs/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developers.optimizely.com/optimizely-data-platform/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developers.optimizely.com/optimizely-data-platform/docs/welcome
- group: operate
  title: ''
  type: Support
  url: https://support.optimizely.com/hc/en-us/categories/25425312908301-Data-Platform
- group: company
  title: ''
  type: Blog
  url: https://www.optimizely.com/insights/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZaiusInc
- group: commercial
  title: ''
  type: Pricing
  url: https://www.optimizely.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.optimizely.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optimizely.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optimizely.com/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.optimizely.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.optimizely.com/hc/en-us/articles/23168838218253-2026-Optimizely-Data-Platform-release-notes
- group: agent
  href: https://artifacts.apis.io/zaius/llms/zaius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaius-llms.txt
- group: build
  href: https://artifacts.apis.io/zaius/packages/zaius-packages.yml
  title: ''
  type: Packages
  url: packages/zaius-packages.yml
- group: build
  href: https://artifacts.apis.io/zaius/packages/zaius-packages.yml
  title: ''
  type: SDKs
  url: packages/zaius-packages.yml
- group: auth
  href: https://artifacts.apis.io/zaius/authentication/zaius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zaius-authentication.yml
- group: design
  href: https://artifacts.apis.io/zaius/conventions/zaius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zaius-conventions.yml
- group: design
  href: https://artifacts.apis.io/zaius/lifecycle/zaius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zaius-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.developers.optimizely.com/optimizely-data-platform/reference/introduction
- group: design
  href: https://artifacts.apis.io/zaius/errors/zaius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zaius-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zaius/data-model/zaius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zaius-data-model.yml
- group: design
  href: https://artifacts.apis.io/zaius/conformance/zaius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zaius-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.optimizely.com/trust-center/compliance
- group: agent
  href: https://artifacts.apis.io/zaius/mcp/zaius-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zaius-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zaius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/zaius/security/zaius-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zaius-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zaius/security/zaius-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zaius-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.optimizely.com/trust-center/security
- group: auth
  href: https://artifacts.apis.io/zaius/security/zaius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaius-domain-security.yml
- group: other
  href: https://artifacts.apis.io/zaius/overlays/zaius-events-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zaius-events-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/zaius/changelog/zaius-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zaius-changelog.yml
- group: operate
  href: https://artifacts.apis.io/zaius/rate-limits/zaius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zaius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zaius/plans/zaius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaius-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/zaius/cli/zaius-cli.yml
  title: ''
  type: CLI
  url: cli/zaius-cli.yml
- group: start
  href: https://artifacts.apis.io/zaius/sandbox/zaius-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zaius-sandbox.yml
- group: build
  href: https://artifacts.apis.io/zaius/mcp/zaius-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zaius-tool-crosswalk.yml
created: '2026-07-17'
description: Zaius is the B2C marketing customer data platform (CDP) that Optimizely acquired in 2021 and now operates as the Optimizely Data Platform (ODP). It unifies customer, event, order, product, and custom data into a single behavioral profile, powers real-time audience segmentation, and drives personalization and orchestrated cross-channel campaigns. ODP exposes a versioned (v3) REST API surface across regional hosts (US/EU/AU) for events, customers, orders, products, objects, lists, consent, exports, schema management, recommendations, and real-time segments, plus a GraphQL query API and Web / React Native / Node SDKs. Authentication is via public (Tracker ID) and private x-api-key keys. Originally a portfolio company of Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Zaius Finops
  primary_unit: ''
  service_category: ''
  slug: zaius-finops
  template: true
image: https://images3.cmp.optimizely.com/Zz1hOTU5MjFjNDY5MWYxMWYxOTU5NmZlODFjZDBjMWExMg==?width=1200
layout: provider
modified: '2026-08-13'
name: Zaius
nav: Providers
network: true
overview: 'Zaius publishes 11 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Compliance API, Consent API, Consent (Legacy) API, and 13 more. Tagged areas include Company, Customer Data Platform, CDP, Marketing, and Personalization.


  The Zaius catalog on APIs.io includes 1 Spectral governance ruleset.


  Zaius'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 33 more developer resources.'
plans:
- name: Zaius Plans Pricing
  plan_count: 1
  slug: zaius-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: Zaius Rate Limits
  slug: zaius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Zaius API Rules
  rule_count: 59
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 16
  slug: zaius-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.72
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 55.0
    developer_ergonomics: 50.0
    discoverability: 78.6
    operational_transparency: 71.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: BR
      standard: lgpd
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 3
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zaius/zaius-2026-08-17T083035.png
security:
- kind: authentication
  name: Zaius Authentication
  slug: zaius-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zaius Domain Security
  slug: zaius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zaius Vulnerability Disclosure
  slug: zaius-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Zaius Trust Center
  slug: zaius-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, HIPAA
skill_count: 2
skills:
- name: Ingest customers and events into ODP
  slug: zaius-ingest-customers-and-events
  url: https://artifacts.apis.io/zaius/skills/zaius-ingest-customers-and-events.md
- name: Manage ODP real-time segments
  slug: zaius-manage-realtime-segments
  url: https://artifacts.apis.io/zaius/skills/zaius-manage-realtime-segments.md
slug: zaius
tags:
- Company
- Customer Data Platform
- CDP
- Marketing
- Personalization
- Segmentation
- E-Commerce
- Customer Data
- Real-Time Audiences
- Event
website: https://www.optimizely.com/products/data-platform
---
