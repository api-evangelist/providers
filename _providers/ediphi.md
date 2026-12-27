---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Private application API powering the Ediphi preconstruction platform and its "Last Mile" automation (Excel integration, reporting). No public OpenAPI/Swagger specification or developer documentation i
  name: Ediphi API
  slug: ediphi-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/ediphi/security/ediphi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ediphi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ediphi.com
- group: operate
  title: ''
  type: Support
  url: https://help.ediphi.com/
- group: company
  title: ''
  type: Blog
  url: https://ediphi.com/blog
- group: start
  title: ''
  type: Login
  url: https://ediphi.com/login
- group: start
  title: ''
  type: SignUp
  url: https://ediphi.com/get-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ediphi.com/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ediphi.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ediphi.com
- group: design
  href: https://artifacts.apis.io/ediphi/lifecycle/ediphi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ediphi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/ediphi/llms/ediphi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ediphi-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ediphi/terms/ediphi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ediphi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ediphi/compliance/ediphi-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ediphi-compliance.yml
- group: other
  href: https://artifacts.apis.io/ediphi/eligibility/ediphi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ediphi-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ediphi/data-license/ediphi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ediphi-data-license.yml
created: '2026-07-17'
description: Ediphi is a cloud-native preconstruction platform for commercial construction contractors that unifies estimating, cost modeling, general conditions and general requirements (GCs & GRs) tracking, bid-package contracting, and a shared cloud unit-price catalog in one real-time collaborative workspace. Founded by Dustin DeVan (founder of BuildingConnected, acquired by Autodesk), it is used by ENR Top 400 general contractors including Hensel Phelps, Suffolk Construction, and DPR Construction. Its "Last Mile" module provides API-driven automation for Excel integration and reporting. Ediphi runs a private application API at api.ediphi.com; as of this profile there is no public developer portal or published API specification.
image: https://cdn.prod.website-files.com/67056bab57657a8d7633ed62/67c9d6d6fe2d2f35fd93c596_OG0image%20(1).png
layout: provider
modified: '2026-07-19'
name: Ediphi
nav: Providers
network: true
overview: 'Ediphi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Preconstruction, Cost Estimating, and Construction Technology.


  Ediphi''s developer surface includes support, engineering blog, signup flow, and 12 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.58
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ediphi/ediphi-2026-07-25T212841.png
security:
- kind: domain-security
  name: Ediphi Domain Security
  slug: ediphi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ediphi Trust Center
  slug: ediphi-trust-center
  summary_line: trust center published
slug: ediphi
tags:
- Company
- Construction
- Preconstruction
- Cost Estimating
- Construction Technology
- Estimating
- Cost Management
- Software-as-a-Service
website: https://ediphi.com
---
