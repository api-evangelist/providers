---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sigma-Aldrich Agentic Access
  operation_count: 6
  slug: sigma-aldrich-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- description: The Sigma-Aldrich Chemical Structure Search API enables substructure, exact structure, and similarity searches against the Sigma-Aldrich chemical catalog using SMILES, InChI, or molecular formula nota
  name: Sigma-Aldrich Chemical Structure Search API
  slug: sigma-aldrich-structure-search-api
- description: The Safety Data Sheet (SDS) API provides programmatic access to GHS- compliant Safety Data Sheets for all Sigma-Aldrich chemical products. Enables EHS systems, LIMS platforms, and safety management so
  name: Sigma-Aldrich Safety Data Sheet API
  slug: sigma-aldrich-sds-api
- baseURL: https://api.sigmaaldrich.com/v1
  baseurl_source: spec
  description: Real-time pricing and global stock availability for Sigma-Aldrich products.
  name: Sigma-Aldrich Pricing and Availability API
  slug: sigma-aldrich-pricing-and-availability-api
- baseURL: https://api.sigmaaldrich.com/v1
  baseurl_source: spec
  description: Product catalog search and retrieval for research chemicals, biochemicals, and laboratory supplies.
  name: Sigma-Aldrich Products API
  slug: sigma-aldrich-products-api
- baseURL: https://api.sigmaaldrich.com/v1
  baseurl_source: spec
  description: Retrieval of GHS-compliant Safety Data Sheets for regulatory compliance and laboratory safety management.
  name: Sigma-Aldrich Safety Data Sheets API
  slug: sigma-aldrich-safety-data-sheets-api
- baseURL: https://api.sigmaaldrich.com/v1
  baseurl_source: spec
  description: Chemical structure search using SMILES, InChI, or molecular formula notation for cheminformatics workflows.
  name: Sigma-Aldrich Structures API
  slug: sigma-aldrich-structures-api
artifact_total: 23
collections:
- collection_type: open
  name: Sigma-Aldrich Product Search Pricing and Availability API
  slug: open-sigma-aldrich-pricing-and-availability-api
- collection_type: open
  name: Sigma-Aldrich Product Search API
  slug: open-sigma-aldrich-product
- collection_type: open
  name: Sigma-Aldrich Product Search Pricing and Availability Products API
  slug: open-sigma-aldrich-products-api
- collection_type: open
  name: Sigma-Aldrich Product Search Pricing and Availability Safety Data Sheets API
  slug: open-sigma-aldrich-safety-data-sheets-api
- collection_type: open
  name: Sigma-Aldrich Product Search Pricing and Availability Structures API
  slug: open-sigma-aldrich-structures-api
common:
- group: commercial
  href: https://artifacts.apis.io/sigma-aldrich/plans/sigma-aldrich-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigma-aldrich-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sigma-aldrich/rate-limits/sigma-aldrich-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sigma-aldrich-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sigma-aldrich/finops/sigma-aldrich-finops.yml
  title: ''
  type: FinOps
  url: finops/sigma-aldrich-finops.yml
- group: agent
  href: https://artifacts.apis.io/sigma-aldrich/agentic-access/sigma-aldrich-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigma-aldrich-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sigma-aldrich/security/sigma-aldrich-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigma-aldrich-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sigma-aldrich/authentication/sigma-aldrich-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sigma-aldrich-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sigma-aldrich
- group: company
  title: ''
  type: Website
  url: https://www.sigmaaldrich.com/
- group: other
  title: ''
  type: ProductCatalog
  url: https://www.sigmaaldrich.com/US/en/catalog
- group: start
  title: ''
  type: SDS Portal
  url: https://www.sigmaaldrich.com/US/en/support/sds-portal
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sigmaaldrich.com/US/en/technical-documents/technical-article/chemistry/labware/sigma-aldrich-developer-portal
- group: other
  title: ''
  type: Parent Company
  url: https://www.merckgroup.com/
created: '2025-01-01'
description: Sigma-Aldrich was a leading life science and high technology company whose biochemical and organic chemical products, kits, and services are used in scientific research, including genomics, proteomics, and drug discovery. Acquired by Merck KGaA in 2015, Sigma-Aldrich now operates as part of MilliporeSigma in North America and Merck in other regions, continuing to provide the world's largest catalog of research chemicals, biochemicals, laboratory equipment, and life science products to researchers globally.
examples:
- key_count: 2
  name: Sigma-Aldrich Search Products Example
  slug: sigma-aldrich-search-products-example
finops:
- has_sources: true
  method: generated
  name: Sigma-Aldrich Finops
  primary_unit: ''
  service_category: Life Science Procurement
  slug: sigma-aldrich-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sigma-aldrich.png
json_schemas:
- name: SigmaAldrichProduct
  property_count: 15
  slug: sigma-aldrich-product
json_structures:
- name: Sigma-Aldrich Product Structure
  property_count: 0
  slug: sigma-aldrich-product-structure
jsonld:
- class_count: 15
  name: Sigma Aldrich Context
  property_count: 8
  slug: sigma-aldrich-context
layout: provider
modified: '2026-05-19'
name: Sigma-Aldrich
nav: Providers
network: true
overview: 'Sigma-Aldrich publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Pricing and Availability API, Products API, Safety Data Sheets API, and 3 more. Tagged areas include Life Sciences, Chemistry, Biochemistry, Laboratory, and Research.


  The Sigma-Aldrich catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sigma-Aldrich''s developer surface includes authentication and 11 more developer resources.'
plans:
- name: Sigma-Aldrich Plans Pricing
  plan_count: 1
  slug: sigma-aldrich-plans-pricing
press:
- date: ''
  title: Sigma-Aldrich Stockholders Approve Acquisition By Merck ...
  url: https://www.prnewswire.com/news-releases/sigma-aldrich-stockholders-approve-acquisition-by-merck-kgaa-300005544.html
- date: ''
  title: 'AIDDISON™: Using AI-Powered Software to Accelerate ...'
  url: https://www.sigmaaldrich.com/deepweb/assets/sigmaaldrich/marketing/global/documents/337/293/aiddison-wp11667en-ms.pdf?srsltid=AfmBOorzcyht-cJN5uA5Ja97HzfX965AcgyqtWRQLv_cgMtvNL4LfhrA
- date: ''
  title: Fast-Tracking Drug Discovery with an AI Boost
  url: https://www.sigmaaldrich.com/US/en/life-science/about-us/stories/drug-discovery-with-an-ai-boost?srsltid=AfmBOoqP93uCOX0sPhIuG8A6P1Vn8EtwfjrTbuqoD8ssLGK4nCo2hQwU
- date: ''
  title: MilliporeSigma Launches First Ever AI Solution to Integrate ...
  url: https://www.sigmaaldrich.com/US/en/collections/press/first-ever-ai-solution-to-integrate-drug-discovery-and-synthesis?srsltid=AfmBOorXdiiwAD3PAloTM009VNX8lrmFD2gsiFCy6Fww9dZyfr6Za1OH
- date: ''
  title: Sigma-Aldrich® and The Scripps Research Institute ...
  url: https://www.fiercebiotech.com/research/sigma-aldrich%C2%AE-and-scripps-research-institute-partner-to-accelerate-commercialization-of
random_paper: 21
rate_limits:
- limit_count: 1
  name: Sigma-Aldrich Rate Limits
  slug: sigma-aldrich-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sigma-Aldrich — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sigma-aldrich-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Sigma-Aldrich API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: sigma-aldrich-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    base: 33.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.17
  coverage:
    artifact_dirs: 21
    catalog_earned: 58.4
    catalog_earned_first_party: 0.0
    catalog_gap: 56.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 67.9
    developer_ergonomics: 30.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sigma-aldrich/sigma-aldrich-2026-06-20T193909.png
security:
- kind: authentication
  name: Sigma-Aldrich Authentication
  slug: sigma-aldrich-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sigma-Aldrich Domain Security
  slug: sigma-aldrich-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sigma-aldrich
tags:
- Life Sciences
- Chemistry
- Biochemistry
- Laboratory
- Research
- Chemical Catalog
website: https://www.sigmaaldrich.com/
---
