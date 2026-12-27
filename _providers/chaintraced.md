---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: ChainTraced Agentic Access
  operation_count: 33
  slug: chaintraced-agentic-access
  summary_line: 33 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Batch status API. The batch endpoints for Transactions respond with a batch ID; poll it here to follow the progress of the batch.
  name: ChainTraced Batch API
  slug: chaintraced-batch-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Callback/Webhook examples to show how we expect the recipient of the callback to implement their API. Authentication is done through secrets in the HTTP Headers. </br></br> All Callbacks sent from Cha
  name: ChainTraced Callback API
  slug: chaintraced-callback-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Transaction Template API. A Certificate Template in this API is a Transaction template in the ChainTraced app. A template ID is set as `lotApprovalTemplateId` on a product to make it the default templ
  name: ChainTraced Certificate Templates API
  slug: chaintraced-certificate-templates-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Transactions Public API. A Certificate in this API is a Transaction in the ChainTraced app. The list endpoints return Lot Transactions (`LOT_APPROVAL`); the create endpoints accept both Lot Transactio
  name: ChainTraced Certificates API
  slug: chaintraced-certificates-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Class Standard API. A class standard defines a set of characteristic requirements; its ID is used when creating characteristic groups on products.
  name: ChainTraced Class Standard API
  slug: chaintraced-class-standard-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Custom Characteristics API. Custom characteristics are company-defined test types, referenced as `characteristicId` on characteristic tests.
  name: ChainTraced Custom Characteristics API
  slug: chaintraced-custom-characteristics-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Custom Fields API. Custom fields are company-defined fields that can be set on products, Manufacturing Lots and Transactions.
  name: ChainTraced Custom Fields API
  slug: chaintraced-custom-fields-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Manufacturing Lot API. A Manufacturing Lot holds the test results, material charge, bill of material and serial numbers that a Lot Transaction is built from.
  name: ChainTraced Manufacturing Lot API
  slug: chaintraced-manufacturing-lot-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Material Standard API. A material standard defines a set of substance requirements; its ID is used when creating substance groups on products.
  name: ChainTraced Material Standard API
  slug: chaintraced-material-standard-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Product Transactions Public API. A Part Approval in this API is a Product Transaction in the ChainTraced app (Transaction type `PART_APPROVAL`).
  name: ChainTraced Part Approvals API
  slug: chaintraced-part-approvals-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Product Branding API. The branding set on a product decides the logo on the generated Transaction PDF.
  name: ChainTraced Product Branding API
  slug: chaintraced-product-branding-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Product API. Products are referenced by product number when creating Manufacturing Lots and Transactions.
  name: ChainTraced Products API
  slug: chaintraced-products-api
- baseURL: https://api-demo.chaintraced.com
  baseurl_source: declared
  description: Traceback API. Follows the environmental data (PCF) of a Transaction back to the environmental data it was linked from.
  name: ChainTraced Traceback API
  slug: chaintraced-traceback-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/chaintraced/capabilities/chaintraced-capability-edges.yml
  title: ChainTraced Business Capability Map
  type: CapabilityMap
  url: capabilities/chaintraced-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/chaintraced/agentic-access/chaintraced-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chaintraced-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/chaintraced/plans/chaintraced-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chaintraced-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/chaintraced/rules/chaintraced-rules.yml
  title: ''
  type: Spectral
  url: rules/chaintraced-rules.yml
- group: design
  href: https://artifacts.apis.io/chaintraced/vocabulary/chaintraced-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/chaintraced-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/chaintraced/data-model/chaintraced-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chaintraced-data-model.yml
- group: design
  href: https://artifacts.apis.io/chaintraced/errors/chaintraced-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chaintraced-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chaintraced/conformance/chaintraced-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chaintraced-conformance.yml
- group: other
  href: https://artifacts.apis.io/chaintraced/hosts/chaintraced-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chaintraced-hosts.yml
- group: other
  href: https://artifacts.apis.io/chaintraced/vendors/chaintraced-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chaintraced-vendors.yml
- group: auth
  href: https://artifacts.apis.io/chaintraced/security/chaintraced-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chaintraced-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chaintraced/authentication/chaintraced-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chaintraced-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.chaintraced.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chaintraced.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.chaintraced.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chaintraced.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chaintraced.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chaintraced.com/privacy-policy
created: '2026-11-29'
description: ChainTraced is a supply chain traceability platform for the metallic value chain, connecting raw‑material producers, mills, distributors, manufacturers and OEMs into a verified data network. Founded in 2019 in Stockholm, the company enables quality assurance, product carbon footprint tracking, digital product passports and PPWR compliance, helping businesses achieve sustainability and regulatory goals.
layout: provider
modified: '2026-11-29'
name: ChainTraced
nav: Providers
network: true
overview: 'ChainTraced publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Batch API, Callback API, Certificate Templates API, and 10 more. Tagged areas include Supply Chain, Traceability, Sustainability, Metals, and Platform.


  The ChainTraced catalog on APIs.io includes 1 Spectral governance ruleset.


  ChainTraced''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, and 13 more developer resources.'
plans:
- name: ChainTraced Plans Pricing
  plan_count: 4
  slug: chaintraced-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: ChainTraced API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: chaintraced-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.8
    catalog_earned_first_party: 12.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 48.8
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chaintraced/chaintraced-2026-12-08T195758.png
security:
- kind: authentication
  name: ChainTraced Authentication
  slug: chaintraced-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ChainTraced Domain Security
  slug: chaintraced-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chaintraced
tags:
- Supply Chain
- Traceability
- Sustainability
- Metals
- Platform
website: https://www.chaintraced.com/
---
