---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.6
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Patch Agentic Access
  operation_count: 13
  slug: patch-io-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 2
apis:
- baseURL: https://api.patch.io/
  baseurl_source: declared
  description: Manage individual line items inside a multi-line carbon credit order.
  name: Patch Order Line Items API
  slug: patch-io-order-line-items-api
- baseURL: https://api.patch.io/
  baseurl_source: declared
  description: Place, retrieve, place, and cancel carbon credit and removal orders.
  name: Patch Orders API
  slug: patch-io-orders-api
- baseURL: https://api.patch.io/
  baseurl_source: declared
  description: Browse and retrieve verified carbon projects across removal and avoidance categories.
  name: Patch Projects API
  slug: patch-io-projects-api
- baseURL: https://api.patch.io/
  baseurl_source: declared
  description: List the technology and parent technology types backing Patch's carbon project taxonomy.
  name: Patch Technology Types API
  slug: patch-io-technology-types-api
artifact_total: 27
collections:
- collection_type: open
  name: Patch Carbon API
  slug: open-patch-io-carbon-api
- collection_type: open
  name: Patch Carbon Order Line Items API
  slug: open-patch-io-order-line-items-api
- collection_type: open
  name: Patch Carbon Order Line Items Orders API
  slug: open-patch-io-orders-api
- collection_type: open
  name: Patch Carbon Order Line Items Projects API
  slug: open-patch-io-projects-api
- collection_type: open
  name: Patch Carbon Order Line Items Technology Types API
  slug: open-patch-io-technology-types-api
common:
- group: other
  href: https://artifacts.apis.io/patch-io/capabilities/patch-io-capability-edges.yml
  title: Patch Business Capability Map
  type: CapabilityMap
  url: capabilities/patch-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/patch-io/agentic-access/patch-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/patch-io-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/patch-io/security/patch-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/patch-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/patch-io/security/patch-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patch-io-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/patch-io/authentication/patch-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/patch-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.patch.io/
- group: other
  title: ''
  type: Platform
  url: https://www.patch.io/platform
- group: other
  title: ''
  type: HowItWorks
  url: https://www.patch.io/how-it-works
- group: docs
  title: ''
  type: Documentation
  url: https://docs.patch.io/
- group: docs
  title: ''
  type: SwaggerUI
  url: https://api.patch.io/api-docs/index.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/patch-technology
- group: company
  title: ''
  type: Blog
  url: https://www.patch.io/blog
- group: build
  title: ''
  type: ClimateNeutral
  url: https://www.patch.io/climate-neutral
- group: company
  title: ''
  type: Careers
  url: https://www.patch.io/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/patch-technology/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/patch-technology
- group: commercial
  title: ''
  type: Pricing
  url: https://www.patch.io/how-it-works
- group: operate
  title: ''
  type: StatusPage
  url: https://status.patch.io
- group: other
  title: ''
  type: X
  url: https://x.com/usepatch
- group: commercial
  href: https://artifacts.apis.io/patch-io/plans/patch-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/patch-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/patch-io/rate-limits/patch-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/patch-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/patch-io/finops/patch-io-finops.yml
  title: ''
  type: FinOps
  url: finops/patch-io-finops.yml
created: '2026-05-23'
description: Patch is an API-first climate platform that helps companies procure carbon credits and removals, run climate strategy programs, and embed climate action into their own products. The core Patch API exposes carbon projects, estimates, and orders so developers can build offset purchase flows directly into checkouts, accounting systems, and ESG products. Patch also runs Radius (network-based impact acceleration), Offtake (climate tech funding and long-term credit access), and an RFP tool for carbon credit procurement. Official SDKs are available for Node.js, Python, Ruby, and other languages, and the API is documented with an OpenAPI 3 spec and Swagger UI.
examples:
- key_count: 2
  name: Patch Create Order Example
  slug: patch-io-create-order-example
- key_count: 2
  name: Patch Place Order Example
  slug: patch-io-place-order-example
- key_count: 2
  name: Patch Retrieve Projects Example
  slug: patch-io-retrieve-projects-example
finops:
- has_sources: false
  method: generated
  name: Patch Finops
  primary_unit: ''
  service_category: API
  slug: patch-io-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/patch-io.png
json_schemas:
- name: Patch Order
  property_count: 13
  slug: patch-io-order
- name: Patch Project
  property_count: 18
  slug: patch-io-project
- name: Patch Technology Type
  property_count: 3
  slug: patch-io-technology-type
json_structures:
- name: Patch Order Structure
  property_count: 9
  slug: patch-io-order-structure
- name: Patch Project Structure
  property_count: 7
  slug: patch-io-project-structure
jsonld:
- class_count: 17
  name: Patch Io Context
  property_count: 10
  slug: patch-io-context
layout: provider
modified: '2026-08-08'
name: Patch
nav: Providers
network: true
overview: 'Patch publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Order Line Items API, Orders API, Projects API, and 1 more. Tagged areas include Climate, Carbon Credits, Carbon Removal, Offsets, and API-First.


  The Patch catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Patch''s developer surface includes authentication, documentation, GitHub presence, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: Patch Plans Pricing
  plan_count: 1
  slug: patch-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Patch Rate Limits
  slug: patch-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Patch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: patch-io-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Patch API Rules
  rule_count: 10
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 5
  slug: patch-io-rules
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.36
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.5
    catalog_earned_first_party: 0.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 71.5
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 33.3
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/patch-io/patch-io-2026-06-20T191438.png
security:
- kind: authentication
  name: Patch Authentication
  slug: patch-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Patch Domain Security
  slug: patch-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Patch Vulnerability Disclosure
  slug: patch-io-vulnerability-disclosure
  summary_line: no policy recorded
slug: patch-io
tags:
- Climate
- Carbon Credits
- Carbon Removal
- Offsets
- API-First
- Embedded Climate
- Marketplace
- Sustainability
- OpenAPI
- SDK
website: https://www.patch.io/
---
