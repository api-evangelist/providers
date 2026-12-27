---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Operations about Auth Check
  name: Ubicquia Auth Check API
  slug: ubicquia-authcheck-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Get Customer Detail
  name: Ubicquia Customer Detail API
  slug: ubicquia-customer-detail-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Operation about fulfillment details
  name: Ubicquia Fulfillment Details API
  slug: ubicquia-fulfillment-details-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Operations about ICCID master
  name: Ubicquia ICCID Master API
  slug: ubicquia-iccid-master-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Operations about Sales Order
  name: Ubicquia Sales Order API
  slug: ubicquia-sales-order-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Import serial Number details
  name: Ubicquia Serial Number API
  slug: ubicquia-serial-number-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: Operation about transformer file upload
  name: Ubicquia Transformer Details API
  slug: ubicquia-transformer-details-api
- baseURL: https://config.api.ubicquia.com/api/
  baseurl_source: declared
  description: User
  name: Ubicquia User API
  slug: ubicquia-user-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/ubicquia/overlays/ubicquia-config-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ubicquia-config-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.ubicquia.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ubicquia.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ubicquia.com/info-and-manuals-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ubicquia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubicquia.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.ubicquia.com/book-a-demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ubicquia.com/contact-us-to-purchase
- group: auth
  title: ''
  type: Compliance
  url: https://www.ubicquia.com/insights/the-ubicquia-security-program
- group: auth
  title: ''
  type: Security
  url: https://www.ubicquia.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/ubicquia/well-known/ubicquia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ubicquia-security.txt
- group: agent
  href: https://artifacts.apis.io/ubicquia/well-known/ubicquia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ubicquia-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ubicquia/llms/ubicquia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubicquia-llms.txt
- group: auth
  href: https://artifacts.apis.io/ubicquia/authentication/ubicquia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubicquia-authentication.yml
- group: design
  href: https://artifacts.apis.io/ubicquia/conventions/ubicquia-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ubicquia-conventions.yml
- group: design
  href: https://artifacts.apis.io/ubicquia/errors/ubicquia-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ubicquia-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ubicquia/lifecycle/ubicquia-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubicquia-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ubicquia/conformance/ubicquia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubicquia-conformance.yml
- group: design
  href: https://artifacts.apis.io/ubicquia/data-model/ubicquia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ubicquia-data-model.yml
- group: build
  href: https://artifacts.apis.io/ubicquia/packages/ubicquia-packages.yml
  title: ''
  type: Packages
  url: packages/ubicquia-packages.yml
- group: commercial
  href: https://artifacts.apis.io/ubicquia/plans/ubicquia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubicquia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ubicquia/rate-limits/ubicquia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ubicquia-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/ubicquia/security/ubicquia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubicquia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ubicquia/security/ubicquia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ubicquia-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/ubicquia/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ubicquia/terms/ubicquia-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubicquia-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubicquia/privacy/ubicquia-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubicquia-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubicquia/compliance/ubicquia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ubicquia-compliance.yml
- group: other
  href: https://artifacts.apis.io/ubicquia/eligibility/ubicquia-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubicquia-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ubicquia/data-license/ubicquia-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubicquia-data-license.yml
created: '2026-09-01'
description: Ubicquia is a Fort Lauderdale, Florida intelligent-infrastructure company that turns streetlights, distribution transformers, and substations that cities and utilities already own into connected, AI-monitored assets. Its plug-in hardware family — UbiCell (NEMA-socket streetlight controller), UbiHub and UbiHub AI+ (streetlight gigabit switch with cameras, edge AI and LTE), UbiGrid DTM+ (distribution transformer monitoring), UbiMetro (streetlight small cell) and UbiSmart AQM+ (air quality) — feeds the UbiVu analytics and asset-management platform, which the company states analyzes 4.3 billion data points daily. Ubicquia serves cities, electric utilities, public safety agencies and enterprises across grid monitoring, intelligent streetlighting, power quality, safety and security, street audit, substation monitoring, and traffic and curb management. It publicly serves an OpenAPI 3.0 description of its device configuration, provisioning and sales-order API at config.api.ubicquia.com,
  and raised a $106M Series D in 2026.
finops:
- has_sources: true
  method: derived
  name: Ubicquia Finops
  primary_unit: ''
  service_category: ''
  slug: ubicquia-finops
  template: true
image: https://cdn.sanity.io/images/1851a3wt/production/6092260ef60a7711ec4ef0ae4785609ee5608d86-3072x1726.webp?w=1200&h=630&fit=crop&auto=format
layout: provider
modified: '2026-09-01'
name: Ubicquia
nav: Providers
network: true
overview: 'Ubicquia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth Check API, Customer Detail API, Fulfillment Details API, and 5 more. Tagged areas include Company, Smart Cities, IoT, Energy, and Utilities.


  The Ubicquia catalog on APIs.io includes 1 Spectral governance ruleset.


  Ubicquia''s developer surface includes engineering blog, support, signup flow, pricing, authentication, and 25 more developer resources.'
plans:
- name: Ubicquia Plans Pricing
  plan_count: 0
  slug: ubicquia-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Ubicquia Rate Limits
  slug: ubicquia-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Ubicquia API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: ubicquia-rules
score:
  band: developing
  composite: 42.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 13.2
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.05
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 51.2
    developer_ergonomics: 15.7
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 42.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubicquia/ubicquia-2026-09-02T164714.png
security:
- kind: authentication
  name: Ubicquia Authentication
  slug: ubicquia-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ubicquia Domain Security
  slug: ubicquia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ubicquia Vulnerability Disclosure
  slug: ubicquia-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Bulk-load device serial numbers from a production file
  slug: ubicquia-bulk-upload-serial-numbers
  url: https://artifacts.apis.io/ubicquia/skills/ubicquia-bulk-upload-serial-numbers.md
- name: Create a Ubicquia sales order and confirm it landed
  slug: ubicquia-create-sales-order
  url: https://artifacts.apis.io/ubicquia/skills/ubicquia-create-sales-order.md
- name: Manage the Ubicquia ICCID (cellular SIM) master inventory
  slug: ubicquia-manage-iccid-inventory
  url: https://artifacts.apis.io/ubicquia/skills/ubicquia-manage-iccid-inventory.md
- name: Load distribution transformer and coil files
  slug: ubicquia-upload-transformer-files
  url: https://artifacts.apis.io/ubicquia/skills/ubicquia-upload-transformer-files.md
- name: Verify a Ubicquia API key and discover the surface
  slug: ubicquia-verify-api-key
  url: https://artifacts.apis.io/ubicquia/skills/ubicquia-verify-api-key.md
slug: ubicquia
tags:
- Company
- Smart Cities
- IoT
- Energy
- Utilities
- Electric Grid
- Streetlights
- Public Safety
- Infrastructure
- Sensors
- Edge AI
- Transformer Monitoring
website: https://www.ubicquia.com/
---
