---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: June Agentic Access
  operation_count: 4
  slug: june-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: Pro Plan add-on API that allows embedding June analytics dashboards directly into customer-facing products, enabling teams to surface product metrics for individual accounts within their own applicati
  name: June Embed API
  slug: embed-api
- description: API for managing data within the June platform, including the ability to delete users and workspaces to support GDPR and privacy compliance requirements.
  name: June Data Deletions API
  slug: data-deletions-api
- baseURL: https://api.june.so/sdk
  baseurl_source: declared
  description: The Companies API from June — 1 operation(s) for companies.
  name: June Companies API
  slug: june-companies-api
- baseURL: https://api.june.so/sdk
  baseurl_source: declared
  description: The Events API from June — 1 operation(s) for events.
  name: June Events API
  slug: june-events-api
- baseURL: https://api.june.so/sdk
  baseurl_source: declared
  description: The Users API from June — 1 operation(s) for users.
  name: June Users API
  slug: june-users-api
- baseURL: https://api.june.so/sdk
  baseurl_source: declared
  description: The Pageviews API from June, for pageviews.
  name: June Pageviews API
  slug: june-pageviews-api
artifact_total: 30
collections:
- collection_type: open
  name: June Tracking Companies API
  slug: open-june-companies-api
- collection_type: open
  name: June Tracking Companies Events API
  slug: open-june-events-api
- collection_type: open
  name: June Tracking Companies Page Views API
  slug: open-june-page-views-api
- collection_type: open
  name: June Tracking Companies Users API
  slug: open-june-users-api
common:
- group: commercial
  href: https://artifacts.apis.io/june/finops/june-finops.yml
  title: ''
  type: FinOps
  url: finops/june-finops.yml
- group: operate
  href: https://artifacts.apis.io/june/rate-limits/june-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/june-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/june/plans/june-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/june-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/june/rules/june-rules.yml
  title: ''
  type: Spectral
  url: rules/june-rules.yml
- group: design
  href: https://artifacts.apis.io/june/rules/june-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/june-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/june/json-ld/june-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/june-context.jsonld
- group: design
  href: https://artifacts.apis.io/june/vocabulary/june-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/june-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/june/data-model/june-data-model.yml
  title: ''
  type: DataModel
  url: data-model/june-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.june.so/security
- group: design
  href: https://artifacts.apis.io/june/errors/june-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/june-problem-types.yml
- group: design
  href: https://artifacts.apis.io/june/conformance/june-conformance.yml
  title: ''
  type: Conformance
  url: conformance/june-conformance.yml
- group: auth
  href: https://artifacts.apis.io/june/well-known/june-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/june-help-security.txt
- group: agent
  href: https://artifacts.apis.io/june/well-known/june-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/june-well-known.yml
- group: other
  href: https://artifacts.apis.io/june/hosts/june-hosts.yml
  title: ''
  type: Hosts
  url: hosts/june-hosts.yml
- group: build
  href: https://artifacts.apis.io/june/integrations/june-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/june-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/june/vendors/june-vendors.yml
  title: ''
  type: Vendors
  url: vendors/june-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.june.so/security
- group: start
  title: ''
  type: GettingStarted
  url: https://www.june.so/docs/quickstart/install
- group: other
  href: https://artifacts.apis.io/june/capabilities/june-capability-edges.yml
  title: June Business Capability Map
  type: CapabilityMap
  url: capabilities/june-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/june/agentic-access/june-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/june-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/june/security/june-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/june-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/june/security/june-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/june-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/june/security/june-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/june-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/june/authentication/june-authentication.yml
  title: ''
  type: Authentication
  url: authentication/june-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.june.so/
- group: docs
  title: ''
  type: Documentation
  url: https://www.june.so/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/juneHQ
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juneso
- group: other
  title: ''
  type: X
  url: https://x.com/juneDotSo
- group: company
  title: ''
  type: Blog
  url: https://www.june.so/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.june.so
- group: commercial
  title: ''
  type: Pricing
  url: https://www.june.so/pricing
- group: other
  href: https://artifacts.apis.io/june/compliance/june-compliance.yml
  title: ''
  type: Attestations
  url: compliance/june-compliance.yml
coverage:
  detail: No OpenAPI or other machine-readable contract could be fetched from the API host despite accessible documentation.
  evidence:
  - status: error
    url: https://api.june.so/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-12'
description: June is a product analytics platform purpose-built for B2B SaaS companies, providing company-level and user-level analytics focused on key SaaS metrics such as activation, retention, and feature adoption. The platform offers a REST-based Tracking API compatible with the Segment protocol, enabling teams to identify users, track events, group users into companies, and record page views. June also provides server-side SDKs for Node.js, Python, and Ruby, as well as client-side JavaScript and React/Next.js libraries. An Embed API (available as a Pro Plan add-on) allows embedding June dashboards directly into customer-facing products, and a Data Deletions API supports GDPR compliance by enabling deletion of user and workspace data.
examples:
- key_count: 4
  name: June Group Company Example
  slug: june-group-company-example
- key_count: 3
  name: June Identify User Example
  slug: june-identify-user-example
- key_count: 4
  name: June Page View Example
  slug: june-page-view-example
- key_count: 5
  name: June Track Event Example
  slug: june-track-event-example
finops:
- has_sources: false
  method: generated
  name: June Finops
  primary_unit: ''
  service_category: ''
  slug: june-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/june.png
json_schemas:
- name: June Group Request
  property_count: 6
  slug: june-group-request
- name: June Identify Request
  property_count: 5
  slug: june-identify-request
- name: June Page Request
  property_count: 5
  slug: june-page-request
- name: SuccessResponse
  property_count: 2
  slug: june-success-response
- name: June Track Request
  property_count: 6
  slug: june-track-request
jsonld:
- class_count: 7
  name: June Context
  property_count: 22
  slug: june-context
layout: provider
modified: '2026-06-12'
name: June
nav: Providers
network: true
overview: 'June publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Companies API, Events API, Users API, and 3 more. Tagged areas include Analytics, Product Analytics, B2B SaaS, Event Tracking, and Segment Compatible.


  The June catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  June''s developer surface includes getting-started guide, authentication, documentation, engineering blog, changelog, pricing, and 27 more developer resources.'
plans:
- name: June Plans Pricing
  plan_count: 2
  slug: june-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 3
  name: June Rate Limits
  slug: june-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: June — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: june-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: June API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: june-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 15.1
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.36
  coverage:
    artifact_dirs: 30
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 68.8
    developer_ergonomics: 34.9
    discoverability: 76.8
    operational_transparency: 35.7
  previous_composite: 47.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/june/june-2026-06-20T183828.png
security:
- kind: authentication
  name: June Authentication
  slug: june-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: June Domain Security
  slug: june-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: June Vulnerability Disclosure
  slug: june-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: June Trust Center
  slug: june-trust-center
  summary_line: SOC 2, GDPR
slug: june
tags:
- Analytics
- Product Analytics
- B2B SaaS
- Event Tracking
- Segment Compatible
- Retention
- Feature Adoption
- Activation
website: https://www.june.so/
---
