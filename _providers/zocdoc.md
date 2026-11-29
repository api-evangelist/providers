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
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Zocdoc Agentic Access
  operation_count: 32
  slug: zocdoc-agentic-access
  summary_line: 32 operations · 11 acting
api_count: 1
apis:
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints for booking, cancelling, and rescheduling appointments, including retrieving current appointment statuses and updated information.
  name: Zocdoc Appointments API
  slug: zocdoc-appointments-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to manage timeslots for providers.
  name: Zocdoc Calendar Integration Timeslots API
  slug: zocdoc-calendar-integration-timeslots-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints for managing API credentials.
  name: Zocdoc Credentials API
  slug: zocdoc-credentials-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve facilities within the developer's directory.
  name: Zocdoc Facilities API
  slug: zocdoc-facilities-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve insurance plans supported by Zocdoc.
  name: Zocdoc Insurance Reference API
  slug: zocdoc-insurance-reference-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints for retrieving and modifying provider location objects and their related insurance plans and availability.
  name: Zocdoc Provider Locations API
  slug: zocdoc-provider-locations-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve providers within the developer's directory.
  name: Zocdoc Providers API
  slug: zocdoc-providers-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve information about the developer's directory.
  name: Zocdoc Reference API
  slug: zocdoc-reference-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve schedulable entities with availability information.
  name: Zocdoc Schedulable Entities API
  slug: zocdoc-schedulable-entities-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Sandbox endpoints to mock webhook behavior
  name: Zocdoc Webhook API
  slug: zocdoc-webhook-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Endpoints to retrieve aggregate review summaries for providers, individually or in batches of up to 100 provider IDs.
  name: Zocdoc Reviews API
  slug: zocdoc-reviews-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Reference endpoints to retrieve the specialties Zocdoc supports and their default visit reasons, optionally filtered by care category.
  name: Zocdoc Specialties API
  slug: zocdoc-specialties-api
- baseURL: https://api-developer.zocdoc.com
  baseurl_source: declared
  description: Reference endpoints to retrieve the visit reasons Zocdoc supports and the specialty each one belongs to. Visit reason drives appointment duration and bookable timeslots.
  name: Zocdoc Visit Reasons API
  slug: zocdoc-visit-reasons-api
artifact_total: 45
asyncapis:
- description: ''
  name: Zocdoc Webhooks
  slug: zocdoc-webhooks
collections:
- collection_type: open
  name: API Documentation appointments API
  slug: open-zocdoc-appointments-api
- collection_type: open
  name: API Documentation appointments calendar-integration-timeslots API
  slug: open-zocdoc-calendar-integration-timeslots-api
- collection_type: open
  name: API Documentation appointments credentials API
  slug: open-zocdoc-credentials-api
- collection_type: open
  name: API Documentation appointments facilities API
  slug: open-zocdoc-facilities-api
- collection_type: open
  name: API Documentation appointments insurance-reference API
  slug: open-zocdoc-insurance-reference-api
- collection_type: open
  name: API Documentation appointments provider-locations API
  slug: open-zocdoc-provider-locations-api
- collection_type: open
  name: API Documentation appointments providers API
  slug: open-zocdoc-providers-api
- collection_type: open
  name: API Documentation appointments reference API
  slug: open-zocdoc-reference-api
- collection_type: open
  name: API Documentation appointments schedulable-entities API
  slug: open-zocdoc-schedulable-entities-api
- collection_type: open
  name: API Documentation appointments webhook API
  slug: open-zocdoc-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/zocdoc/capabilities/zocdoc-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zocdoc-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zocdoc/agentic-access/zocdoc-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zocdoc-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zocdoc/security/zocdoc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zocdoc-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zocdoc/authentication/zocdoc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zocdoc-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zocdoc/scopes/zocdoc-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zocdoc-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.zocdoc.com
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.zocdoc.com/guides
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Zocdoc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zocdoc
- group: company
  title: ''
  type: Blog
  url: https://medium.com/zocdoc-engineering
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zocdoc.com/about/news/zocdoc-launches-its-first-ever-public-api-platform-zocdoc-for-developers/
- group: other
  title: ''
  type: X
  url: https://x.com/Zocdoc
- group: commercial
  href: https://artifacts.apis.io/zocdoc/plans/zocdoc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zocdoc-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zocdoc/rate-limits/zocdoc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zocdoc-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zocdoc/finops/zocdoc-finops.yml
  title: ''
  type: FinOps
  url: finops/zocdoc-finops.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/vocabulary/zocdoc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zocdoc-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/zocdoc/json-schema/zocdoc-provider.json
  title: ''
  type: JSONSchema
  url: json-schema/zocdoc-provider.json
- group: design
  href: https://artifacts.apis.io/zocdoc/json-ld/zocdoc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zocdoc-context.jsonld
- group: design
  href: https://artifacts.apis.io/zocdoc/rules/zocdoc-jsonschema-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/zocdoc-jsonschema-spectral-rules.yml
- group: build
  href: https://artifacts.apis.io/zocdoc/examples/book-appointment-request.json
  title: ''
  type: Examples
  url: examples/book-appointment-request.json
- group: agent
  href: https://artifacts.apis.io/zocdoc/llms/zocdoc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zocdoc-llms.txt
- group: agent
  href: https://artifacts.apis.io/zocdoc/well-known/zocdoc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zocdoc-well-known.yml
- group: build
  href: https://artifacts.apis.io/zocdoc/packages/zocdoc-packages.yml
  title: ''
  type: Packages
  url: packages/zocdoc-packages.yml
- group: agent
  href: https://artifacts.apis.io/zocdoc/mcp/zocdoc-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zocdoc-mcp.yml
- group: build
  href: https://artifacts.apis.io/zocdoc/mcp/zocdoc-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/zocdoc-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/zocdoc/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/conformance/zocdoc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zocdoc-conformance.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/errors/zocdoc-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zocdoc-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/lifecycle/zocdoc-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zocdoc-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/conventions/zocdoc-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zocdoc-conventions.yml
- group: operate
  href: https://artifacts.apis.io/zocdoc/changelog/zocdoc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zocdoc-changelog.yml
- group: start
  href: https://artifacts.apis.io/zocdoc/sandbox/zocdoc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zocdoc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/data-model/zocdoc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zocdoc-data-model.yml
- group: design
  href: https://artifacts.apis.io/zocdoc/asyncapi/zocdoc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zocdoc-webhooks.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zocdoc.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.zocdoc.com/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://api-docs.zocdoc.com/guides
- group: operate
  title: ''
  type: Support
  url: https://api-docs.zocdoc.com/guides/faqs
- group: start
  title: ''
  type: SignUp
  url: https://developer.zocdoc.com/#api-form
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zocdoc.com/about/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zocdoc.com/about/consumer-health-data-privacy-policy/
created: '2026-06-13'
description: Zocdoc is a healthcare appointment booking platform that provides a REST API for accessing provider availability, booking appointments, managing insurance verification, and patient scheduling. The Zocdoc for Developers platform enables integration with Zocdoc's provider network through patient booking, provider calendar integration, and insurance APIs using OAuth 2.0 authentication with both sandbox and production environments.
examples:
- key_count: 2
  name: Availability Response
  slug: availability-response
- key_count: 2
  name: Book Appointment Request
  slug: book-appointment-request
- key_count: 2
  name: Book Appointment Response
  slug: book-appointment-response
finops:
- has_sources: true
  method: derived
  name: Zocdoc Finops
  primary_unit: ''
  service_category: ''
  slug: zocdoc-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zocdoc.png
json_schemas:
- name: Appointment
  property_count: 6
  slug: zocdoc-appointment
- name: Availability
  property_count: 3
  slug: zocdoc-availability
- name: Provider
  property_count: 16
  slug: zocdoc-provider
jsonld:
- class_count: 0
  name: Zocdoc Context
  property_count: 70
  slug: zocdoc-context
layout: provider
modified: '2026-08-15'
name: Zocdoc
nav: Providers
network: true
overview: 'Zocdoc publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Appointments API, Calendar Integration Timeslots API, Credentials API, and 10 more. Tagged areas include Healthcare, Appointments, Booking, Providers, and Insurance.


  The Zocdoc catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zocdoc''s developer surface includes authentication, documentation, engineering blog, pricing, code examples, changelog, sandbox, and 34 more developer resources.'
plans:
- name: Zocdoc Plans Pricing
  plan_count: 2
  slug: zocdoc-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Zocdoc Rate Limits
  slug: zocdoc-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Zocdoc — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: zocdoc-jsonschema-spectral-rules
scopes:
- name: Zocdoc Scopes
  scope_count: 10
  slug: zocdoc-scopes
  summary_line: 10 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.1
      facet: regulatory
      mean: 12.1
      score: 32.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.2
  coverage:
    artifact_dirs: 39
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 28.0
    contract_quality: 65.1
    developer_ergonomics: 64.3
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zocdoc/zocdoc-2026-06-20T201932.png
security:
- kind: authentication
  name: Zocdoc Authentication
  slug: zocdoc-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Zocdoc Domain Security
  slug: zocdoc-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zocdoc Vulnerability Disclosure
  slug: zocdoc-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 5
skills:
- name: zocdoc-book-appointment
  slug: zocdoc-book-appointment
- name: zocdoc-doctor-finder
  slug: zocdoc-doctor-finder
- name: zocdoc-manage-appointment
  slug: zocdoc-manage-appointment
- name: zocdoc-publish-provider-availability
  slug: zocdoc-publish-provider-availability
- name: zocdoc-sync-insurance-offerings
  slug: zocdoc-sync-insurance-offerings
slug: zocdoc
tags:
- Healthcare
- Appointments
- Booking
- Providers
- Insurance
- Telehealth
- Scheduling
website: https://www.zocdoc.com
---
