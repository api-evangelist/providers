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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Tealium Agentic Access
  operation_count: 18
  slug: tealium-agentic-access
  summary_line: 18 operations · 7 acting
api_count: 6
apis:
- description: Sends authenticated events from any application via HTTP requests into the Tealium Customer Data Hub. Supports single-event and bulk-event endpoints (up to 10 events per request) with regional routing
  name: Tealium Collect HTTP API
  slug: tealium-collect-http-api
- description: Provides programmatic access to iQ Tag Management configuration, allowing retrieval and modification of tags, load rules, events, variables, JavaScript extensions, and tag templates within an iQ profi
  name: Tealium iQ Profiles API
  slug: tealium-iq-profiles-api
- description: Queries full visitor profile records from the AudienceStream Customer Data Hub, returning audience memberships, badges, and attribute values for a given visitor. Used to retrieve the complete live pro
  name: Tealium Visitor Profile API
  slug: tealium-visitor-profile-api
- description: Supports GDPR and CCPA compliance by allowing retrieval and deletion of visitor profile records from the Customer Data Hub. Provides endpoints to look up all known data about a specific visitor and to
  name: Tealium Visitor Privacy API
  slug: tealium-visitor-privacy-api
- description: A high-performance, configurable endpoint that retrieves a targeted slice of live visitor context for real-time personalization, AI systems, and cross-channel experiences. Operates through customizabl
  name: Tealium Moments API
  slug: tealium-moments-api
- description: Enables bulk import and export of event and audience data between Tealium and external systems. Supports the Tealium Events App for streaming event records. Rate limits are 500 events per second and 5
  name: Tealium Data Connect API
  slug: tealium-data-connect-api
- baseURL: https://platform.tealiumapis.com/v3
  baseurl_source: declared
  description: The Auth API from Tealium — 1 operation(s) for auth.
  name: Tealium Auth API
  phrasing_intents:
  - id: generateBearerToken
    intent: Get a bearer token for Tealium APIs
    question: How do I exchange my email and API key for a Tealium bearer token?
  phrasing_ops: 1
  slug: tealium-auth-api
- baseURL: https://platform.tealiumapis.com/v3
  baseurl_source: declared
  description: The Collect API from Tealium — 6 operation(s) for collect.
  name: Tealium Collect API
  phrasing_intents:
  - id: collectEventGet
    intent: Send a tracking event as a pixel GET
    question: Can I send an event with a plain GET request that returns a tracking pixel?
  - id: collectEventPost
    intent: Send one event as a JSON POST
    question: How do I post a single event to Tealium Collect as a JSON body?
  - id: collectBulkEvent
    intent: Send a batch of up to 10 events
    question: Can I send several tracking events in one request instead of one at a time?
  - id: collectRegionalEvent
    intent: Send one event to a regional collect host
    question: How do I send a single event to the region-specific host returned by authentication?
  - id: collectRegionalBulkEvent
    intent: Send a batch of events to a regional host
    question: Can I batch up to 10 events to my region-specific collect endpoint?
  - id: collectIntegrationEvent
    intent: Send an event through a webhook data source
    question: How do I push an event from a webhook into a specific Tealium data source?
  phrasing_ops: 6
  slug: tealium-collect-api
- baseURL: https://platform.tealiumapis.com/v3
  baseurl_source: declared
  description: The Customer API from Tealium — 2 operation(s) for customer.
  name: Tealium Customer API
  phrasing_intents:
  - id: getVisitorProfile
    intent: Look up a visitor's full profile
    question: How do I fetch a visitor's audiences, badges and attributes by their email or customer ID?
  - id: getHistoricalVisitorProfile
    intent: Look up a visitor's historical profile only
    question: How do I get only the stored historical profile for a visitor, not live data?
  phrasing_ops: 2
  slug: tealium-customer-api
- baseURL: https://platform.tealiumapis.com/v3
  baseurl_source: declared
  description: The Personalization API from Tealium — 2 operation(s) for personalization.
  name: Tealium Personalization API
  phrasing_intents:
  - id: getMomentsByVisitorId
    intent: Get personalization moments for an anonymous visitor
    question: How do I fetch a Moments engine's live context for an anonymous visitor GUID?
  - id: getMomentsByAttributeValue
    intent: Get personalization moments by a known identifier
    question: Can I look up a visitor's personalization moments server-side using their email or customer ID?
  phrasing_ops: 2
  slug: tealium-personalization-api
- baseURL: https://platform.tealiumapis.com/v3
  baseurl_source: declared
  description: The Privacy API from Tealium — 3 operation(s) for privacy.
  name: Tealium Privacy API
  phrasing_intents:
  - id: getPrivacyVisitor
    intent: Retrieve a visitor's data for a privacy request
    question: How do I export everything stored about a person to answer a GDPR access request?
  - id: deletePrivacyVisitor
    intent: Erase a visitor's data for GDPR or CCPA
    question: How do I delete a person's data from the Customer Data Hub for a right-to-be-forgotten request?
  - id: getDeleteTransactionStatus
    intent: Check the status of a data deletion request
    question: Has my visitor deletion request finished yet?
  - id: getVisitorIdAttributes
    intent: List the visitor ID attributes for a profile
    question: Which visitor ID attributes are configured, and what are their numeric IDs?
  phrasing_ops: 4
  slug: tealium-privacy-api
- description: 'The public WordPress REST API (wp-json) of the Tealium website at tealium.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Tealium Website (WordPress REST)
  slug: tealium-com-website-wordpress-rest
artifact_total: 42
asyncapis:
- description: ''
  name: Tealium Webhooks
  slug: tealium-webhooks
collections:
- collection_type: open
  name: Tealium AI Read API
  slug: open-tealium-ai-read
- collection_type: open
  name: Tealium Authentication Auth API
  slug: open-tealium-auth-api
- collection_type: open
  name: Tealium Authentication Auth Collect API
  slug: open-tealium-collect-api
- collection_type: open
  name: Tealium Authentication Auth Customer API
  slug: open-tealium-customer-api
- collection_type: open
  name: Tealium Authentication Auth Personalization API
  slug: open-tealium-personalization-api
- collection_type: open
  name: Tealium Authentication Auth Privacy API
  slug: open-tealium-privacy-api
common:
- group: other
  href: https://artifacts.apis.io/tealium/capabilities/tealium-capability-edges.yml
  title: Tealium Business Capability Map
  type: CapabilityMap
  url: capabilities/tealium-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tealium/overlays/tealium-ai-read-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tealium-ai-read-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tealium/agentic-access/tealium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tealium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tealium/security/tealium-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tealium-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tealium/security/tealium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tealium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tealium/authentication/tealium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tealium-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://tealium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tealium.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Tealium
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tealium
- group: company
  title: ''
  type: Blog
  url: https://tealium.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tealium.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tealium.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/tealium
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.tealium.com/release-notes/
- group: commercial
  href: https://artifacts.apis.io/tealium/plans/tealium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tealium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tealium/rate-limits/tealium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tealium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tealium/finops/tealium-finops.yml
  title: ''
  type: FinOps
  url: finops/tealium-finops.yml
- group: agent
  href: https://artifacts.apis.io/tealium/mcp/tealium-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tealium-mcp.yml
- group: build
  href: https://artifacts.apis.io/tealium/packages/tealium-packages.yml
  title: ''
  type: Packages
  url: packages/tealium-packages.yml
- group: build
  href: https://artifacts.apis.io/tealium/packages/tealium-packages.yml
  title: ''
  type: SDKs
  url: packages/tealium-packages.yml
- group: agent
  href: https://artifacts.apis.io/tealium/well-known/tealium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tealium-well-known.yml
- group: agent
  href: https://artifacts.apis.io/tealium/llms/tealium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tealium-llms.txt
- group: design
  href: https://artifacts.apis.io/tealium/conventions/tealium-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tealium-conventions.yml
- group: design
  href: https://artifacts.apis.io/tealium/errors/tealium-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tealium-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tealium/lifecycle/tealium-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tealium-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tealium/changelog/tealium-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tealium-changelog.yml
- group: design
  href: https://artifacts.apis.io/tealium/conformance/tealium-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tealium-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tealium.com/security/
- group: start
  href: https://artifacts.apis.io/tealium/sandbox/tealium-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tealium-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tealium/data-model/tealium-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tealium-data-model.yml
- group: design
  href: https://artifacts.apis.io/tealium/asyncapi/tealium-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tealium-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/tealium/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tealium/vocabulary/tealium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tealium-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tealium/rules/tealium-jsonschema-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/tealium-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/tealium/json-ld/tealium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tealium-context.jsonld
- group: build
  href: https://artifacts.apis.io/tealium/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tealium.com/developer-center/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tealium.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tealium.com/api/v3/getting-started/request-format/
- group: operate
  title: ''
  type: Support
  url: https://tealium.com/customer-support-packages/
- group: start
  title: ''
  type: Login
  url: https://my.tealiumiq.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tealium.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tealium.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/tealium/terms/tealium-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tealium-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tealium/privacy/tealium-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tealium-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tealium/compliance/tealium-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tealium-compliance.yml
- group: other
  href: https://artifacts.apis.io/tealium/eligibility/tealium-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tealium-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tealium/ai-preferences/tealium-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tealium-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tealium/data-license/tealium-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tealium-data-license.yml
created: '2026-06-13'
description: Tealium is a customer data platform (CDP) providing REST APIs for iQ Tag Management and AudienceStream — enabling enterprises to manage tags, audiences, attributes, connectors, and real-time event data collection across web, mobile, and server-side channels. The Tealium Customer Data Hub unifies data collection via the Collect HTTP API, real-time visitor profiling via the Visitor Profile and Moments APIs, tag and load-rule management via the iQ Profiles API, and privacy compliance via the Visitor Privacy API.
examples:
- key_count: 4
  name: Tealium Collect Bulk Event Example
  slug: tealium-collect-bulk-event-example
- key_count: 4
  name: Tealium Collect Single Event Example
  slug: tealium-collect-single-event-example
- key_count: 4
  name: Tealium Moments Response Example
  slug: tealium-moments-response-example
- key_count: 3
  name: Tealium Visitor Privacy Delete Example
  slug: tealium-visitor-privacy-delete-example
finops:
- has_sources: true
  method: derived
  name: Tealium Finops
  primary_unit: ''
  service_category: ''
  slug: tealium-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tealium.png
json_schemas:
- name: Tealium Authentication Response
  property_count: 2
  slug: tealium-auth-response
- name: Tealium Bulk Event Payload
  property_count: 2
  slug: tealium-bulk-event-payload
- name: Tealium Event Payload
  property_count: 6
  slug: tealium-event-payload
- name: Tealium Moments API Response
  property_count: 6
  slug: tealium-moments-response
- name: Tealium Visitor Profile
  property_count: 7
  slug: tealium-visitor-profile
jsonld:
- class_count: 4
  name: Tealium Context
  property_count: 53
  slug: tealium-context
layout: provider
mcp_servers:
- description: Tealium operates a first-party, fully managed remote MCP server in front of the Moments API. AI systems connect over Streamable HTTP to retrieve a targeted slice of live visitor context — audiences, b
  name: Tealium MCP Server
  slug: tealium-personalization-mcp
modified: '2026-08-13'
name: Tealium
nav: Providers
network: true
overview: 'Tealium publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Auth API, Collect API, Customer API, and 9 more. Tagged areas include Customer Data Platform, CDP, Tag Management, Audience Stream, and Real-Time Events.


  The Tealium catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tealium''s developer surface includes authentication, documentation, engineering blog, pricing, release notes, changelog, sandbox, and 43 more developer resources.'
plans:
- name: Tealium Plans Pricing
  plan_count: 3
  slug: tealium-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Tealium Rate Limits
  slug: tealium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Tealium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: tealium-jsonschema-spectral-rules
score:
  band: strong
  composite: 66.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.27
  coverage:
    artifact_dirs: 44
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 41.7
    contract_quality: 60.5
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.7
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tealium/tealium-2026-06-20T194955.png
security:
- kind: authentication
  name: Tealium Authentication
  slug: tealium-authentication
  summary_line: http/apiKey/none · 4 schemes
- kind: domain-security
  name: Tealium Domain Security
  slug: tealium-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tealium Trust Center
  slug: tealium-trust-center
  summary_line: SSAE18 SOC 2 Type II, ISO/IEC 27001, ISO/IEC 27018, ISO/IEC 27701:2019, HIPAA & HITECH, TISAX, TX-RAMP, Cloud Security Alliance (CSA), GDPR, CCPA
skill_count: 4
skills:
- name: tealium-authenticate
  slug: tealium-authenticate
  url: https://artifacts.apis.io/tealium/skills/tealium-authenticate.md
- name: tealium-collect-events
  slug: tealium-collect-events
  url: https://artifacts.apis.io/tealium/skills/tealium-collect-events.md
- name: tealium-privacy-erasure
  slug: tealium-privacy-erasure
  url: https://artifacts.apis.io/tealium/skills/tealium-privacy-erasure.md
- name: tealium-visitor-context
  slug: tealium-visitor-context
  url: https://artifacts.apis.io/tealium/skills/tealium-visitor-context.md
slug: tealium
tags:
- Customer Data Platform
- CDP
- Tag Management
- Audience Stream
- Real-Time Events
- Visitor Profiles
- Audience Segmentation
- Data Collection
- Privacy Compliance
- Personalization
website: https://tealium.com/
---
