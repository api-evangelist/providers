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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Landcor Data Agentic Access
  operation_count: 12
  slug: landcor-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.landcor.com
  baseurl_source: declared
  description: The AVM Summary API from Landcor Data — 1 operation(s) for avm summary.
  name: Landcor Data AVM Summary API
  slug: landcor-avm-summary-api
- baseURL: https://api.landcor.com
  baseurl_source: declared
  description: The Comparables API from Landcor Data — 1 operation(s) for comparables.
  name: Landcor Data Comparables API
  slug: landcor-comparables-api
- baseURL: https://api.landcor.com
  baseurl_source: declared
  description: The Health API from Landcor Data — 1 operation(s) for health.
  name: Landcor Data Health API
  slug: landcor-health-api
- baseURL: https://api.landcor.com
  baseurl_source: declared
  description: The Property API from Landcor Data — 4 operation(s) for property.
  name: Landcor Data Property API
  slug: landcor-property-api
- baseURL: https://api.landcor.com
  baseurl_source: declared
  description: The Valuation API from Landcor Data — 5 operation(s) for valuation.
  name: Landcor Data Valuation API
  slug: landcor-valuation-api
arazzos:
- description: Resolve a BC street address to a Landcor PID, then pull property detail, the AVM valuation range and the valuation history.
  name: Landcor — address to valuation
  slug: landcor-address-to-valuation
- description: Run a proposed mortgage amount against Landcor's AVM value for a BC property and retrieve the password-protected PDF valuation report for the file.
  name: Landcor — loan-to-value check and valuation report
  slug: landcor-ltv-check-and-report
artifact_total: 15
collections:
- collection_type: open
  name: Landcor Property API
  slug: open-landcor-property-api
common:
- group: other
  href: https://artifacts.apis.io/landcor/capabilities/landcor-capability-edges.yml
  title: Landcor Data Business Capability Map
  type: CapabilityMap
  url: capabilities/landcor-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/landcor/agentic-access/landcor-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/landcor-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/landcor/security/landcor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/landcor-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/landcor/authentication/landcor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/landcor-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://api.landcor.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.landcor.com/redoc
- group: design
  href: https://artifacts.apis.io/landcor/conventions/landcor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/landcor-conventions.yml
- group: design
  href: https://artifacts.apis.io/landcor/errors/landcor-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/landcor-problem-types.yml
- group: design
  href: https://artifacts.apis.io/landcor/lifecycle/landcor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/landcor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/landcor/conformance/landcor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/landcor-conformance.yml
- group: design
  href: https://artifacts.apis.io/landcor/data-model/landcor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/landcor-data-model.yml
- group: agent
  href: https://artifacts.apis.io/landcor/mcp/landcor-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/landcor-mcp.yml
- group: build
  href: https://artifacts.apis.io/landcor/mcp/landcor-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/landcor-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/landcor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/landcor/arazzo/landcor-address-to-valuation.yml
  title: Landcor — address to valuation
  type: Arazzo
  url: arazzo/landcor-address-to-valuation.yml
- group: design
  href: https://artifacts.apis.io/landcor/arazzo/landcor-ltv-check-and-report.yml
  title: Landcor — loan-to-value check and valuation report
  type: Arazzo
  url: arazzo/landcor-ltv-check-and-report.yml
- group: agent
  href: https://artifacts.apis.io/landcor/llms/landcor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/landcor-llms.txt
- group: other
  href: https://artifacts.apis.io/landcor/overlays/landcor-property-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/landcor-property-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/landcor/well-known/landcor-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/landcor-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.landcor.com/
- group: other
  title: ''
  type: Products
  url: https://www.landcor.com/online-property-tools/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.landcor.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://store.landcor.com/user/user_add.aspx
- group: start
  title: ''
  type: Login
  url: https://store.landcor.com/user/login.aspx
- group: operate
  title: ''
  type: Support
  url: https://www.landcor.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://www.landcor.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.landcor.com/about-us/landcor-news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.landcor.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.landcor.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.landcor.com/acceptable-use/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://www.landcor.com/security-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Landcor
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/landcor-data-corporation
- group: commercial
  href: https://artifacts.apis.io/landcor/terms/landcor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/landcor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/landcor/privacy/landcor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/landcor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/landcor/eligibility/landcor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/landcor-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/landcor/data-license/landcor-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/landcor-data-license.yml
created: '2026-07-26'
description: 'Landcor Data Corporation is a New Westminster, British Columbia property data and automated valuation company, founded in 2000, that sells residential valuations, assessment detail and land title documents across the roughly 1.9 million residential properties in BC. It sits in the valuation and public-record layer of the Canadian value chain rather than the listings layer: its inputs are BC Assessment detail, Land Title and Survey Authority (LTSA) title and document search, BC Registry Services, municipal tax certificates and materials licensed from the Integrated Cadastral Information Society (ICIS), and its outputs are the Valuator AVM report, the Adjusted Value Profiler, the Property Profiler, Title Search Plus and historic valuation reports sold to lenders, appraisers, notaries, insurers and brokerages. Its API posture is the unusual case in this study: a real, live, anonymously readable machine-readable contract exists with no developer programme around it. The host api.landcor.com
  runs a FastAPI service on Azure App Service in Canada Central that serves a valid OpenAPI 3.1.0 document titled "Landcor Property API" version 0.1.0 at /openapi.json, with Swagger UI at /docs and ReDoc at /redoc, all returning HTTP 200 without credentials. Twelve operations cover property search, property detail, PDF report retrieval, valuation range, valuation history, loan-to-value checks, neighbourhood sales series, comparables, address autocomplete and an AVM narrative summary. Every operation except /health requires an HTTP Bearer token and returns 401 "Missing token" without one, and no route to obtain that token is published anywhere: landcor.com carries no developer, API, partner or data-licensing page, does not link api.landcor.com at all, and the store.landcor.com self-serve account is for buying individual reports through the web store, not for API credentials. RESO is absent, which is the expected Canadian answer. Landcor is not among the nineteen Canadian organizations RESO
  lists as members, holds no Web API or Data Dictionary certification, exposes no OData $metadata document, and uses its own PID identifier rather than the RESO Universal Property Identifier. No open, unlicensed dataset is published: the underlying assessment, title and cadastral data is licensed to Landcor from provincial bodies and resold, so the public record itself is a commercial product here.'
image: https://www.landcor.com/wp-content/uploads/2026/01/favicon-152.png
layout: provider
modified: '2026-07-26'
name: Landcor Data
nav: Providers
network: true
overview: 'Landcor Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including AVM Summary API, Comparables API, Health API, and 2 more. Tagged areas include Real Estate, Canada, Valuation, AVM, and Property Records.


  The Landcor Data catalog on APIs.io includes 1 Spectral governance ruleset.


  Landcor Data''s developer surface includes authentication, documentation, API reference, pricing, signup flow, support, engineering blog, and 30 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Landcor Data API Rules
  rule_count: 50
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 5
  slug: landcor-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.7
  coverage:
    artifact_dirs: 31
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 57.1
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/landcor/landcor-2026-08-07T171419.png
security:
- kind: authentication
  name: Landcor Data Authentication
  slug: landcor-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Landcor Data Domain Security
  slug: landcor-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Pull Landcor comparables and neighbourhood market context
  slug: landcor-comparables-and-market
  url: https://artifacts.apis.io/landcor/skills/landcor-comparables-and-market.md
- name: Run a Landcor loan-to-value check
  slug: landcor-mortgage-ltv-check
  url: https://artifacts.apis.io/landcor/skills/landcor-mortgage-ltv-check.md
- name: Value a BC property with Landcor
  slug: landcor-value-a-property
  url: https://artifacts.apis.io/landcor/skills/landcor-value-a-property.md
slug: landcor
tags:
- Real Estate
- Canada
- Valuation
- AVM
- Property Records
- Title
- Land Registry
- Mortgage
- PropTech
- Property Data
website: https://www.landcor.com/
---
