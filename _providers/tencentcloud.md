---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API reference for Tencent Cloud services
  name: Tencent Cloud API
  slug: tencent-cloud-api
- description: The Exampleobject API from Tencent Cloud — 1 operation(s) for exampleobject.
  name: Tencent Cloud Exampleobject API
  phrasing_intents:
  - id: get_exampleobject
    intent: Get an example object
    question: How do I read an example object from COS?
  - id: put_exampleobject
    intent: Upload an example object
    question: How do I upload an example object to COS?
  phrasing_ops: 2
  slug: tencentcloud-exampleobject-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/tencentcloud/plans/tencentcloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tencentcloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tencentcloud/rules/tencentcloud-rules.yml
  title: ''
  type: Spectral
  url: rules/tencentcloud-rules.yml
- group: design
  href: https://artifacts.apis.io/tencentcloud/conformance/tencentcloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tencentcloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tencentcloud/llms/tencentcloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tencentcloud-llms.txt
- group: other
  href: https://artifacts.apis.io/tencentcloud/hosts/tencentcloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tencentcloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/tencentcloud/vendors/tencentcloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tencentcloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/tencentcloud/packages/tencentcloud-packages.yml
  title: ''
  type: SDKs
  url: packages/tencentcloud-packages.yml
- group: build
  href: https://artifacts.apis.io/tencentcloud/packages/tencentcloud-packages.yml
  title: ''
  type: Packages
  url: packages/tencentcloud-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tencentcloud.com/
- group: auth
  href: https://artifacts.apis.io/tencentcloud/security/tencentcloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tencentcloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tencentcloud.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cloud.tencent.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://cloud.tencent.com/document/product
- group: docs
  title: ''
  type: APIReference
  url: https://cloud.tencent.com/document/api
- group: start
  title: ''
  type: GettingStarted
  url: https://cloud.tencent.com/guide
- group: operate
  title: ''
  type: Support
  url: https://cloud.tencent.com/act
- group: company
  title: ''
  type: Blog
  url: https://cloud.tencent.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://buy.cloud.tencent.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.tencent.com/register
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/tencentcloud/workspace
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on discovered hosts.
  evidence:
  - status: 404
    url: https://api.tencentcloud.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Tencent Cloud provides a comprehensive suite of cloud computing services, including compute, storage, database, AI, and networking solutions for enterprises and developers worldwide. It offers a global infrastructure, advanced security, and integrated AI capabilities, supporting a wide range of industries and enabling digital transformation.
layout: provider
modified: '2026-10-03'
name: Tencent Cloud
nav: Providers
network: true
overview: 'Tencent Cloud is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Exampleobject API, and 1 more. Tagged areas include Cloud, Computing, Artificial Intelligence, Infrastructure, and Services.


  The Tencent Cloud catalog on APIs.io includes 1 Spectral governance ruleset.


  Tencent Cloud''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 13 more developer resources.'
plans:
- name: Tencent Cloud Plans Pricing
  plan_count: 3
  slug: tencentcloud-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Tencent Cloud API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: tencentcloud-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.35
  coverage:
    artifact_dirs: 16
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 11.7
    developer_ergonomics: 53.5
    discoverability: 60.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 30.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tencentcloud/tencentcloud-2026-10-11T130800.png
security:
- kind: domain-security
  name: Tencent Cloud Domain Security
  slug: tencentcloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tencentcloud
tags:
- Cloud
- Computing
- Artificial Intelligence
- Infrastructure
- Services
- Tencent
website: https://www.tencentcloud.com
---
