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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: BlueCargo Agentic Access
  operation_count: 7
  slug: bluecargo-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.bluecargo.io/v1
  baseurl_source: declared
  description: The bookings API from BlueCargo, for bookings.
  name: BlueCargo Bookings API
  slug: bluecargo-bookings-api
- baseURL: https://api.bluecargo.io/v1
  baseurl_source: declared
  description: The carriers API from BlueCargo, for carriers.
  name: BlueCargo Carriers API
  slug: bluecargo-carriers-api
- baseURL: https://api.bluecargo.io/v1
  baseurl_source: declared
  description: The shipments API from BlueCargo, for shipments.
  name: BlueCargo Shipments API
  slug: bluecargo-shipments-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/bluecargo/capabilities/bluecargo-capability-edges.yml
  title: BlueCargo Business Capability Map
  type: CapabilityMap
  url: capabilities/bluecargo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bluecargo/agentic-access/bluecargo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluecargo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bluecargo/rules/bluecargo-rules.yml
  title: ''
  type: Spectral
  url: rules/bluecargo-rules.yml
- group: design
  href: https://artifacts.apis.io/bluecargo/vocabulary/bluecargo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluecargo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bluecargo/data-model/bluecargo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluecargo-data-model.yml
- group: design
  href: https://artifacts.apis.io/bluecargo/errors/bluecargo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bluecargo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bluecargo/conformance/bluecargo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluecargo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bluecargo/llms/bluecargo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluecargo-llms.txt
- group: other
  href: https://artifacts.apis.io/bluecargo/hosts/bluecargo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluecargo-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluecargo/vendors/bluecargo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluecargo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bluecargo.io/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://www.bluecargo.io/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bluecargo.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bluecargo.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.bluecargo.io/press/applying-ai-to-the-logistics-industry
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bluecargo
- group: auth
  href: https://artifacts.apis.io/bluecargo/authentication/bluecargo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluecargo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bluecargo/security/bluecargo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluecargo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.bluecargo.io/
created: '2026-12-10'
description: BlueCargo provides a freight audit platform for enterprise shippers, using data-driven analytics to identify billing errors and overcharges. Their service calculates the correct freight charges, helping companies reduce costs and improve financial accuracy. Backed by Y Combinator, BlueCargo aims to bring transparency to freight billing and streamline audit processes for large-scale logistics operations.
image: https://s3.us-west-1.amazonaws.com/erl-cdn.bluecargo.io/marketing/Thunbmail.png
layout: provider
modified: '2026-12-10'
name: BlueCargo
nav: Providers
network: true
overview: 'BlueCargo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Bookings API, Carriers API, and Shipments API. Tagged areas include Company, Freight, Audit, Logistics, and Software-as-a-Service.


  The BlueCargo catalog on APIs.io includes 1 Spectral governance ruleset.


  BlueCargo''s developer surface includes signup flow, pricing, authentication, and 16 more developer resources.'
plans:
- name: BlueCargo Plans Pricing
  plan_count: 0
  slug: bluecargo-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: BlueCargo API Rules
  rule_count: 34
  severity_counts:
    error: 30
    hint: 0
    info: 3
    warn: 1
  slug: bluecargo-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 52.7
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 4.8
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: BlueCargo Authentication
  slug: bluecargo-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: BlueCargo Domain Security
  slug: bluecargo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluecargo
tags:
- Company
- Freight
- Audit
- Logistics
- Software-as-a-Service
website: http://www.bluecargo.io/
---
