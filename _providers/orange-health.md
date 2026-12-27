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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://partner-api.orangehealth.in
  baseurl_source: declared
  description: Create and manage diagnostic collection orders.
  name: Orange Health Orders API
  slug: orange-health-orders-api
- baseURL: https://partner-api.orangehealth.in
  baseurl_source: declared
  description: Retrieve order status and structured test results.
  name: Orange Health Results API
  slug: orange-health-results-api
- baseURL: https://partner-api.orangehealth.in
  baseurl_source: declared
  description: Check whether a location is serviceable and fetch available slots.
  name: Orange Health Serviceability API
  slug: orange-health-serviceability-api
- baseURL: https://partner-api.orangehealth.in
  baseurl_source: declared
  description: The Orange Health Partner API API from Orange Health — 0 operation(s) for orange health partner api.
  name: Orange Health Orange Health Partner API
  slug: orange-health-orange-health-partner-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Orange Health Webhooks
  slug: orange-health-webhooks
collections:
- collection_type: open
  name: Orange Health Partner Orders API
  slug: open-orange-health-orders-api
- collection_type: open
  name: Orange Health Partner Orders Results API
  slug: open-orange-health-results-api
- collection_type: open
  name: Orange Health Partner Orders Serviceability API
  slug: open-orange-health-serviceability-api
common:
- group: other
  href: https://artifacts.apis.io/orange-health/overlays/orange-health-partner-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orange-health-partner-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.orangehealth.in/
- group: docs
  title: ''
  type: Documentation
  url: https://orangehealth.docs.apiary.io/
- group: docs
  title: ''
  type: APIReference
  url: https://orangehealth.docs.apiary.io/
- group: company
  title: ''
  type: Blog
  url: https://www.orangehealth.in/blog
- group: operate
  title: ''
  type: Support
  url: https://www.orangehealth.in/corporate-partners
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orangehealth.in/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orangehealth.in/privacy-policy
- group: auth
  href: https://artifacts.apis.io/orange-health/authentication/orange-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orange-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orange-health/security/orange-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orange-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orange-health/security/orange-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orange-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orange-health/security/orange-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orange-health-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/orange-health/well-known/orange-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orange-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/orange-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orange-health/asyncapi/orange-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/orange-health-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/orange-health/mcp/orange-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/orange-health-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/orange-health/terms/orange-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orange-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orange-health/privacy/orange-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orange-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orange-health/eligibility/orange-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orange-health-eligibility.yml
created: '2026-07-17'
description: Orange Health Labs is an Indian at-home diagnostics laboratory serving Bengaluru, Delhi, Gurgaon, Noida and Hyderabad, offering 60-minute home sample collection and test results within about six hours. Its Partner API (documented on Apiary as the "Partner API Public Order Flow") lets healthcare partners, employers and apps check location serviceability and slots, create home-collection, lab-drop-off and health-camp orders, track order status, reschedule, cancel and add on tests, and pull structured investigation-level test results. Order lifecycle transitions (order.created through order.completed / order.cancelled) are delivered as HMAC-SHA256 signed webhooks. Authentication is an api_key request header.
image: https://d1wi3p9y2i20go.cloudfront.net/website/homepage/dweb/hero-section/hero-new.webp
layout: provider
modified: '2026-07-20'
name: Orange Health
nav: Providers
network: true
overview: 'Orange Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Orders API, Results API, Serviceability API, and 1 more. Tagged areas include Company, Mobile, Healthcare, Diagnostics, and Lab Testing.


  The Orange Health catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Orange Health''s developer surface includes documentation, API reference, engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Orange Health API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: orange-health-rules
score:
  band: thin
  composite: 31.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 12.1
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 23.1
    developer_ergonomics: 35.5
    discoverability: 73.2
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 31.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orange-health/orange-health-2026-08-07T190830.png
security:
- kind: authentication
  name: Orange Health Authentication
  slug: orange-health-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Orange Health Domain Security
  slug: orange-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orange Health Vulnerability Disclosure
  slug: orange-health-vulnerability-disclosure
  summary_line: contact published
skill_count: 2
skills:
- name: Book an at-home diagnostic collection
  slug: orange-health-book-home-collection
  url: https://artifacts.apis.io/orange-health/skills/orange-health-book-home-collection.md
- name: Reschedule, add-on, or cancel a collection order
  slug: orange-health-manage-order-lifecycle
  url: https://artifacts.apis.io/orange-health/skills/orange-health-manage-order-lifecycle.md
slug: orange-health
tags:
- Company
- Mobile
- Healthcare
- Diagnostics
- Lab Testing
- Home Collection
- Webhook
- India
website: https://www.orangehealth.in/
---
