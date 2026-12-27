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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cargomatic.com
  baseurl_source: declared
  description: Endpoints dealing with authenticating to the API
  name: Cargomatic Authorization API
  slug: cargomatic-authorization-api
- baseURL: https://api.cargomatic.com
  baseurl_source: declared
  description: Endpoints for Cargomatic Carriers and Drivers
  name: Cargomatic Carrier API
  slug: cargomatic-carrier-api
- baseURL: https://api.cargomatic.com
  baseurl_source: declared
  description: The Document API from Cargomatic — 2 operation(s) for document.
  name: Cargomatic Document API
  slug: cargomatic-document-api
- baseURL: https://api.cargomatic.com
  baseurl_source: declared
  description: Endpoints for Cargomatic Shippers
  name: Cargomatic Shipper API
  slug: cargomatic-shipper-api
- baseURL: https://api.cargomatic.com
  baseurl_source: declared
  description: Endpoints for managing shipment stops
  name: Cargomatic Stops API
  slug: cargomatic-stops-api
artifact_total: 15
collections:
- collection_type: open
  name: Cargomatic Public Authorization API
  slug: open-cargomatic-authorization-api
- collection_type: open
  name: Cargomatic Public Authorization Carrier API
  slug: open-cargomatic-carrier-api
- collection_type: open
  name: Cargomatic Public Authorization Document API
  slug: open-cargomatic-document-api
- collection_type: open
  name: Cargomatic Public Authorization Shipper API
  slug: open-cargomatic-shipper-api
- collection_type: open
  name: Cargomatic Public Authorization Stops API
  slug: open-cargomatic-stops-api
common:
- group: other
  href: https://artifacts.apis.io/cargomatic/capabilities/cargomatic-capability-edges.yml
  title: Cargomatic Business Capability Map
  type: CapabilityMap
  url: capabilities/cargomatic-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/cargomatic/overlays/cargomatic-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cargomatic-public-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://cargomatic.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.cargomatic.com/#/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.cargomatic.com/#/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.cargomatic.com/#/
- group: operate
  title: ''
  type: Support
  url: https://cargomatic.com/support/
- group: operate
  title: ''
  type: SupportContact
  url: https://cargomatic.com/support/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://cargomatic.com/support/faq/
- group: company
  title: ''
  type: Blog
  url: https://cargomatic.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cargomatic
- group: start
  title: ''
  type: SignUp
  url: https://cargomatic.com/sign-up/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cargomatic.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cargomatic.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://cargomatic.com/about/careers/
- group: company
  title: ''
  type: About
  url: https://cargomatic.com/about/
- group: operate
  title: ''
  type: SupportEmail
  url: mailto:apisupport@cargomatic.com
- group: auth
  href: https://artifacts.apis.io/cargomatic/authentication/cargomatic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cargomatic-authentication.yml
- group: design
  href: https://artifacts.apis.io/cargomatic/errors/cargomatic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cargomatic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cargomatic/conventions/cargomatic-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cargomatic-conventions.yml
- group: design
  href: https://artifacts.apis.io/cargomatic/conformance/cargomatic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cargomatic-conformance.yml
- group: design
  href: https://artifacts.apis.io/cargomatic/data-model/cargomatic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cargomatic-data-model.yml
- group: design
  href: https://artifacts.apis.io/cargomatic/lifecycle/cargomatic-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cargomatic-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cargomatic/sandbox/cargomatic-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cargomatic-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cargomatic/mcp/cargomatic-mcp.yml
  title: Cargomatic MCP Server manifest (candidate)
  type: X-MCPServerCandidate
  url: mcp/cargomatic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cargomatic/llms/cargomatic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cargomatic-llms.txt
- group: auth
  href: https://artifacts.apis.io/cargomatic/security/cargomatic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cargomatic-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cargomatic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/cargomatic/terms/cargomatic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cargomatic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cargomatic/privacy/cargomatic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cargomatic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cargomatic/eligibility/cargomatic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cargomatic-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cargomatic/ai-preferences/cargomatic-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cargomatic-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cargomatic/data-license/cargomatic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cargomatic-data-license.yml
created: '2026-07-17'
description: Cargomatic is a technology-enabled marketplace for local freight and drayage that connects shippers with a network of more than 35,000 professional truck drivers across the top 20 ports in the continental United States. Its platform automates quoting, booking, dispatch, tracking, and document exchange for drayage, intermodal, less-than-truckload (LTL), full-truckload (FTL), and white-glove final-mile delivery. Cargomatic exposes a public REST API (the Cargomatic Public API) so shippers and carriers can automate the same quoting, order-creation, shipment-status, stop-management, driver-assignment, and document workflows available in the Cargomatic portal, authenticating with JWT bearer tokens issued from an authentication endpoint. The company is headquartered in Long Beach, California and is backed by Canaan Partners and the SoftBank Vision Fund.
image: https://cargomatic.com/wp-content/uploads/2021/01/cargomatic-logo.png
layout: provider
modified: '2026-07-18'
name: Cargomatic
nav: Providers
network: true
overview: 'Cargomatic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authorization API, Carrier API, Document API, and 2 more. Tagged areas include Company, Logistics, Freight, Drayage, and Transportation.


  The Cargomatic catalog on APIs.io includes 1 Spectral governance ruleset.


  Cargomatic''s developer surface includes documentation, API reference, support, FAQ, engineering blog, signup flow, authentication, and 26 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Cargomatic API Rules
  rule_count: 59
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 8
  slug: cargomatic-rules
score:
  band: thin
  composite: 38.8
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
    base: 38.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.76
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 61.1
    developer_ergonomics: 25.0
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/cargomatic/cargomatic-2026-07-25T204608.png
security:
- kind: authentication
  name: Cargomatic Authentication
  slug: cargomatic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Cargomatic Domain Security
  slug: cargomatic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Accept a shipment and dispatch a driver with Cargomatic
  slug: cargomatic-carrier-dispatch
  url: https://artifacts.apis.io/cargomatic/skills/cargomatic-carrier-dispatch.md
- name: Quote, order, and create a shipment with Cargomatic
  slug: cargomatic-quote-to-shipment
  url: https://artifacts.apis.io/cargomatic/skills/cargomatic-quote-to-shipment.md
slug: cargomatic
tags:
- Company
- Logistics
- Freight
- Drayage
- Transportation
- Supply Chain
- Shipping
- Trucking
- Marketplace
- Intermodal
website: https://cargomatic.com/
---
