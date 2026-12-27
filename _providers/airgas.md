---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Airgas provides industrial, medical, and specialty gases and related products. The Airgas online platform supports B2B ordering, account management, order tracking, digital proof of delivery, and supp
  name: Airgas
  slug: airgas
artifact_total: 33
common:
- group: commercial
  href: https://artifacts.apis.io/airgas/plans/airgas-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/airgas-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/airgas/rate-limits/airgas-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/airgas-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/airgas/finops/airgas-finops.yml
  title: ''
  type: FinOps
  url: finops/airgas-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.airgas.com/
- group: auth
  href: https://artifacts.apis.io/airgas/security/airgas-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airgas-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.airgas.com
- group: start
  title: ''
  type: GettingStarted
  url: https://www.airgas.com/solutions
- group: company
  title: ''
  type: About
  url: https://www.airgas.com/company
- group: operate
  title: ''
  type: Support
  url: https://www.airgas.com/customer-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.airgas.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.airgas.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.airgas.com/airgas_newsroom
- group: start
  title: ''
  type: Login
  url: https://www.airgas.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.airgas.com/resources
- group: design
  href: https://artifacts.apis.io/airgas/conformance/airgas-conformance.yml
  title: ''
  type: Conformance
  url: conformance/airgas-conformance.yml
- group: agent
  href: https://artifacts.apis.io/airgas/llms/airgas-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airgas-llms.txt
- group: company
  title: ''
  type: Jobs
  url: https://www.airgas.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/airgas
- group: design
  title: Airgas Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/airgas/refs/heads/main/vocabulary/airgas-vocabulary.yaml
- group: build
  title: ''
  type: Integrations
  url: https://www.airgas.com/marketplace
- group: commercial
  href: https://artifacts.apis.io/airgas/terms/airgas-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/airgas-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/airgas/privacy/airgas-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airgas-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/airgas/eligibility/airgas-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/airgas-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/airgas/data-license/airgas-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airgas-data-license.yml
coverage:
  checked: '2026-08-30'
  detail: Airgas markets machine-to-machine integration — cXML/OCI punchout, hosted catalogs, and EDI order, ASN and invoice documents — on its eBusiness Solutions page, but publishes no endpoint, no supplier setup document and no contract; the page's only next step is the Airgas SupplySync contact form that hands you to the eBusiness Solutions team.
  evidence:
  - status: 200
    url: https://www.airgas.com/solutions/ebusiness-solutions
  - status: 200
    url: https://www.airgas.com/solutions/ebusiness-solutions/contact-us
  - status: 404
    url: https://www.airgas.com/openapi.json
  - status: 404
    url: https://www.airgas.com/.well-known/api-catalog
  reason: sales-gate
  state: gated
created: '2026-03-23'
description: Airgas is a leading supplier of industrial, medical, and specialty gases as well as welding equipment, safety products, and MRO supplies. An Air Liquide company, Airgas serves aerospace, construction, food and beverage, healthcare, metal fabrication, and energy industries. Airgas provides B2B e-business solutions including online ordering, supply chain management, and digital proof-of-delivery capabilities.
examples:
- key_count: 8
  name: Airgas Account Example
  slug: airgas-account-example
- key_count: 9
  name: Airgas Order Example
  slug: airgas-order-example
- key_count: 10
  name: Airgas Product Example
  slug: airgas-product-example
features:
- description: B2B online ordering portal for industrial gases, welding, and safety products.
  name: Online Ordering
- description: Customer account management with order history and invoicing.
  name: Account Management
- description: Mobile application for reordering supplies from previous orders.
  name: Mobile Reorder App
- description: Total gas management and supply chain optimization for industrial customers.
  name: Supply Chain Solutions
- description: Digital POD documents for order verification and record keeping.
  name: Digital Proof of Delivery
- description: Comprehensive gas supply management for industrial and healthcare operations.
  name: Total Gas Management
- description: Full line of safety equipment, PPE, and compliance products.
  name: Safety Product Line
finops:
- has_sources: false
  method: generated
  name: Airgas Finops
  primary_unit: request
  service_category: API
  slug: airgas-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/airgas.png
integrations:
- description: Parent company providing global gas supply chain integration.
  name: Air Liquide
- description: Integration with enterprise procurement systems for automated ordering.
  name: E-Procurement Platforms
- description: Supply chain integration with ERP systems for order management.
  name: ERP Systems
- description: Medical gas supply chain integration with hospital procurement systems.
  name: Healthcare Systems
json_schemas:
- name: Account
  property_count: 8
  slug: airgas-account
- name: Order
  property_count: 9
  slug: airgas-order
- name: Product
  property_count: 10
  slug: airgas-product
json_structures:
- name: Airgas Account Structure
  property_count: 8
  slug: airgas-account-structure
- name: Airgas Order Structure
  property_count: 9
  slug: airgas-order-structure
- name: Airgas Product Structure
  property_count: 10
  slug: airgas-product-structure
jsonld:
- class_count: 5
  name: Airgas Context
  property_count: 16
  slug: airgas-context
layout: provider
modified: '2026-08-30'
name: Airgas
nav: Providers
network: true
overview: 'Airgas is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Industrial Gases, Welding, Safety, and B2B.


  The Airgas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Airgas'' developer surface includes developer portal, getting-started guide, support, engineering blog, documentation, and 19 more developer resources.'
plans:
- name: Airgas Plans Pricing
  plan_count: 0
  slug: airgas-plans-pricing
press:
- date: ''
  title: Air Liquide to Buy South Korea's DIG Airgas for $3 Billion
  url: https://www.wsj.com/business/deals/air-liquide-to-buy-south-koreas-dig-airgas-for-3-billion-65105308
- date: ''
  title: Air Liquide Inks $13.4B Deal For Industrial Gas Co. Airgas
  url: https://www.law360.com/mergersacquisitions/articles/728213/air-liquide-inks-13-4b-deal-for-industrial-gas-co-airgas
- date: ''
  title: 'DIG Airgas acquisition: a key milestone for Air Liquide''s ...'
  url: https://www.airliquide.com/stories/industry/dig-airgas-acquisition-key-milestone-air-liquides-growth-asia
- date: ''
  title: CI Capital Partners Completes Sale of Tech Air to Airgas, ...
  url: https://www.prnewswire.com/news-releases/ci-capital-partners-completes-sale-of-tech-air-to-airgas-an-air-liquide-company-300814859.html
- date: ''
  title: Air Liquide continues on its successful trajectory in Q1 2026
  url: https://www.webdisclosure.com/press-release/air-liquide-epa-ai-growth-performance-and-record-investments-air-liquide-continues-on-its-successful-trajectory-in-q1-2026-w7jxGDiQpbI
random_paper: 31
rate_limits:
- limit_count: 0
  name: Airgas Rate Limits
  slug: airgas-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Airgas — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: airgas-jsonschema-spectral-rules
score:
  band: thin
  composite: 31.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 12.1
      score: 13.3
      weight: 0.15
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.51
  coverage:
    artifact_dirs: 24
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 41.7
    contract_quality: 17.5
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 31.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airgas/airgas-2026-07-25T195437.png
security:
- kind: domain-security
  name: Airgas Domain Security
  slug: airgas-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airgas
tags:
- Fortune 500
- Industrial Gases
- Welding
- Safety
- B2B
- Supply Chain
- Manufacturing
- Healthcare
use_cases:
- description: Supply of oxygen, argon, nitrogen, acetylene, and specialty gases for manufacturing.
  name: Industrial Gas Supply
- description: Medical-grade oxygen, nitrous oxide, and specialty gases for healthcare facilities.
  name: Medical Gas Supply
- description: Welding gas blends, equipment, and consumables for fabrication shops.
  name: Welding Operations
- description: Food-grade CO2, nitrogen, and other gases for food processing and packaging.
  name: Food & Beverage
- description: Specialty gases and gas management for aerospace manufacturing.
  name: Aerospace
- description: PPE, fall protection, and safety equipment for workplace compliance.
  name: Safety Compliance
website: https://www.airgas.com/
---
