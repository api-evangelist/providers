---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Air Products and Chemicals provides industrial, specialty, and process gases including hydrogen, helium, nitrogen, oxygen, argon, and carbon dioxide. The company also offers gas generation equipment, '
  name: Air Products and Chemicals
  slug: air-products
artifact_total: 32
common:
- group: commercial
  href: https://artifacts.apis.io/air-products-and-chemicals/plans/air-products-and-chemicals-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/air-products-and-chemicals-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/air-products-and-chemicals/rate-limits/air-products-and-chemicals-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/air-products-and-chemicals-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/air-products-and-chemicals/finops/air-products-and-chemicals-finops.yml
  title: ''
  type: FinOps
  url: finops/air-products-and-chemicals-finops.yml
- group: auth
  href: https://artifacts.apis.io/air-products-and-chemicals/security/air-products-and-chemicals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/air-products-and-chemicals-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/air-products
- group: company
  title: Air Products Website
  type: Website
  url: https://www.airproducts.com/
- group: docs
  title: Air Products Industrial Gases
  type: Documentation
  url: https://www.airproducts.com/gases
- group: docs
  title: Air Products Hydrogen Solutions
  type: Documentation
  url: https://www.airproducts.com/hydrogen
- group: start
  title: Air Products Investor Relations
  type: Portal
  url: https://investors.airproducts.com/
- group: docs
  title: Air Products Sustainability
  type: Documentation
  url: https://www.airproducts.com/company/sustainability
- group: commercial
  title: Air Products Privacy Notice
  type: PrivacyPolicy
  url: https://www.airproducts.com/privacy-notice
- group: start
  title: Air Products Careers
  type: Portal
  url: https://www.airproducts.com/careers
- group: operate
  title: Air Products Customer Support
  type: Support
  url: https://www.airproducts.com/customer-support
- group: company
  title: Air Products News Center
  type: Blog
  url: https://www.airproducts.com/company/news-center
- group: commercial
  title: Air Products Terms and Conditions
  type: TermsOfService
  url: https://www.airproducts.com/legal-documents/air-products-terms-and-conditions
- group: start
  title: MyAirProducts Sign In
  type: Login
  url: https://account.airproducts.com/login
- group: docs
  title: Air Products Smart Technology
  type: Documentation
  url: https://www.airproducts.com/services/smart-technology
- group: auth
  title: Air Products ISO Certifications
  type: Compliance
  url: https://www.airproducts.com/company/sustainability/certifications
- group: design
  href: https://artifacts.apis.io/air-products-and-chemicals/conformance/air-products-and-chemicals-conformance.yml
  title: Air Products Conformance Record
  type: Conformance
  url: conformance/air-products-and-chemicals-conformance.yml
- group: agent
  href: https://artifacts.apis.io/air-products-and-chemicals/llms/air-products-and-chemicals-llms.txt
  title: Air Products llms.txt
  type: LLMsTxt
  url: llms/air-products-and-chemicals-llms.txt
- group: other
  href: https://artifacts.apis.io/air-products-and-chemicals/privacy/air-products-and-chemicals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/air-products-and-chemicals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/air-products-and-chemicals/compliance/air-products-and-chemicals-compliance.yml
  title: ''
  type: Attestations
  url: compliance/air-products-and-chemicals-compliance.yml
coverage:
  checked: '2026-08-30'
  detail: Air Products runs a live Axway (Vordel) API gateway at api.airproducts.com that answers every anonymous path - including "/" and "?wsdl" - with an HTTP 404 SOAP fault:MessageBlocked, and the only other digital surfaces (MyAirProducts ordering and Smart Technology tank telemetry) redirect to the account.airproducts.com login, so the contract is reachable only by an existing contracted customer.
  evidence:
  - status: 404
    url: https://api.airproducts.com/
  - status: 404
    url: https://api.airproducts.com/?wsdl
  - status: 200
    url: https://apdirect.airproducts.com/
  - status: 404
    url: https://www.airproducts.com/openapi.json
  - status: 404
    url: https://www.airproducts.com/llms.txt
  - status: 404
    url: https://www.airproducts.com/.well-known/security.txt
  reason: customer-only-docs
  state: gated
created: '2025-02-17'
description: Air Products and Chemicals, Inc. is a global industrial gases company founded in 1940 and headquartered in Allentown, Pennsylvania. It is one of the largest producers of hydrogen and helium worldwide, supplying atmospheric, process, and specialty gases including nitrogen, oxygen, argon, hydrogen, helium, and carbon dioxide, as well as related equipment and engineering services to customers in manufacturing, healthcare, technology, energy, and other industries. Air Products does not currently provide a public developer API, developer portal, or machine-readable contract. A live Axway (Vordel) API gateway operates at api.airproducts.com but blocks every anonymous path with a SOAP MessageBlocked fault, and customer ordering and tank telemetry sit behind the MyAirProducts login; integration is provisioned bilaterally under a gas supply agreement.
examples:
- key_count: 8
  name: Airproducts Gas Order Example
  slug: airproducts-gas-order-example
- key_count: 8
  name: Airproducts Industrial Gas Product Example
  slug: airproducts-industrial-gas-product-example
- key_count: 8
  name: Airproducts Tank Telemetry Example
  slug: airproducts-tank-telemetry-example
features:
- description: Bulk and packaged supply of atmospheric gases (N2, O2, Ar), process gases, and specialty gases to industrial customers.
  name: Industrial Gas Supply
- description: World-scale hydrogen production via steam methane reforming, electrolysis, and other methods for industrial and clean energy applications.
  name: Hydrogen Production and Supply
- description: One of the world's largest helium suppliers with global distribution network for industrial, medical, and scientific users.
  name: Helium Supply Chain
- description: On-site gas generation systems including nitrogen generators, hydrogen generators, and oxygen generators.
  name: Gas Generation Equipment
- description: Air separation units and liquefaction plants for nitrogen, oxygen, argon, and other cryogenic gases.
  name: Liquefied Gas Technology
- description: Hydrogen fueling stations and distribution infrastructure for fuel cell vehicles and industrial hydrogen use.
  name: Hydrogen Fueling Infrastructure
- description: Engineering, design, and project management for industrial gas infrastructure and chemical plants.
  name: Industrial Engineering Services
finops:
- has_sources: true
  method: generated
  name: Air Products and Chemicals Finops
  primary_unit: ''
  service_category: Industrial Gases / Chemicals
  slug: air-products-and-chemicals-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/air-products-and-chemicals.png
integrations:
- description: SAP ERP integration for order management and supply chain operations with industrial customers.
  name: SAP
- description: Electronic Data Interchange for automated purchase orders and invoicing with large industrial accounts.
  name: EDI
- description: Remote monitoring of tank levels and gas consumption via IoT-connected sensors at customer sites.
  name: IoT Sensors
json_schemas:
- name: GasOrder
  property_count: 8
  slug: airproducts-gas-order
- name: IndustrialGasProduct
  property_count: 8
  slug: airproducts-industrial-gas-product
- name: TankTelemetry
  property_count: 8
  slug: airproducts-tank-telemetry
json_structures:
- name: Airproducts Gas Order Structure
  property_count: 8
  slug: airproducts-gas-order-structure
- name: Airproducts Industrial Gas Product Structure
  property_count: 8
  slug: airproducts-industrial-gas-product-structure
- name: Airproducts Tank Telemetry Structure
  property_count: 8
  slug: airproducts-tank-telemetry-structure
jsonld:
- class_count: 3
  name: Airproducts Context
  property_count: 12
  slug: airproducts-context
layout: provider
modified: '2026-08-30'
name: Air Products and Chemicals
nav: Providers
network: true
overview: 'Air Products and Chemicals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial Gases, Chemicals, Energy, Manufacturing, and Hydrogen.


  The Air Products and Chemicals catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Air Products and Chemicals'' developer surface includes documentation, developer portal, support, engineering blog, and 18 more developer resources.'
plans:
- name: Air Products and Chemicals Plans Pricing
  plan_count: 1
  slug: air-products-and-chemicals-plans-pricing
press:
- date: ''
  title: Air Products to Showcase Glass Industry Solutions at 86th ...
  url: https://www.stocktitan.net/news/APD/air-products-to-showcase-industrial-gas-solutions-at-the-86th-q2ley1a37ofs.html
- date: ''
  title: Air Products & Chemicals, Inc.
  url: https://www.energy.gov/hgeo/air-products-chemicals-inc
- date: ''
  title: 'Air Products and Chemicals'' AI Strategy: Analysis of ...'
  url: https://www.klover.ai/air-products-and-chemicals-ai-strategy-analysis-of-dominance-in-industrial-gas-ai/
- date: ''
  title: 2025 Annual Report
  url: https://www.airproducts.com/-/media/files/en/900/900-25-045-glb-annual-report-2025.pdf
- date: ''
  title: Air Products & Chemicals Inc. APD
  url: https://decarbonfuse.com/companies/air-products-chemicals-inc
random_paper: 19
rate_limits:
- limit_count: 1
  name: Air Products and Chemicals Rate Limits
  slug: air-products-and-chemicals-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Air Products and Chemicals — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: air-products-and-chemicals-jsonschema-spectral-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 13.2
      score: 15.9
      weight: 0.15
    base: 25.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/air-products-and-chemicals/air-products-and-chemicals-2026-10-11T140413.png
security:
- kind: domain-security
  name: Air Products and Chemicals Domain Security
  slug: air-products-and-chemicals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: air-products-and-chemicals
tags:
- Industrial Gases
- Chemicals
- Energy
- Manufacturing
- Hydrogen
- Enterprise
use_cases:
- description: Ultra-high-purity nitrogen, hydrogen, and specialty gases for semiconductor fab processes.
  name: Semiconductor Manufacturing
- description: Medical oxygen, nitrous oxide, nitrogen, and helium for hospitals and medical applications.
  name: Healthcare and Medical Gases
- description: Nitrogen and argon for heat treatment, welding, and steel production atmosphere control.
  name: Metal Manufacturing
- description: Green and blue hydrogen production for zero-emission industrial processes and transportation fuel.
  name: Clean Hydrogen Energy
- description: Food-grade CO2, nitrogen, and cryogenic freezing solutions for food processing and preservation.
  name: Food and Beverage
- description: Process gases and hydrogen for petrochemical refining and chemical synthesis applications.
  name: Chemical Processing
website: https://www.airproducts.com/
---
