---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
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
api_count: 7
apis:
- description: Programmatic access to Chemius Safety Data Sheet (SDS) creation, retrieval, and version control. Supports multilingual SDS generation aligned with CLP 1272/2008, REACH 1907/2006, and GHS formats.
  name: Chemius Safety Data Sheet API
  slug: sds-api
- description: API for generating and retrieving Technical Data Sheets (TDS) for chemical products, including version control and translation.
  name: Chemius Technical Data Sheet API
  slug: tds-api
- description: API for generating ADR (European Agreement concerning the International Carriage of Dangerous Goods by Road) transport documentation for chemical shipments.
  name: Chemius ADR Transport API
  slug: adr-api
- description: API for integrating Chemius product, SDS, TDS, and label data with enterprise ERP systems for synchronized chemical product information.
  name: Chemius ERP Integration API
  slug: erp-api
- description: API for generating regulatory-compliant chemical product labels with QR codes, hazard pictograms, and multilingual content.
  name: Chemius Label API
  slug: label-api
- description: API exposing chemical product data, SDSs, and TDSs for embedding in e-commerce experiences and customer-facing web shops.
  name: Chemius Web Shop API
  slug: web-shop-api
- description: API for rendering Chemius SDSs, TDSs, labels, and other compliance documents as PDF artifacts for distribution and archival.
  name: Chemius PDF API
  slug: pdf-api
artifact_total: 34
common:
- group: auth
  href: https://artifacts.apis.io/chemius/security/chemius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chemius-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/chemius
- group: company
  title: ''
  type: Website
  url: https://www.chemius.net/
- group: docs
  title: ''
  type: Documentation
  url: https://www.chemius.net/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chemius.net/our-pricing/
- group: operate
  title: ''
  type: Contact
  url: https://www.chemius.net/about-us/
- group: operate
  title: ''
  type: Support
  url: https://www.chemius.net/help-center/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.chemius.net/efficient-safety-data-sheets-start-here/
- group: start
  title: ''
  type: SignUp
  url: https://my.chemius.net/register
- group: start
  title: ''
  type: Login
  url: https://my.chemius.net/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chemius.net/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chemius.net/privacy-policy/
- group: design
  href: https://artifacts.apis.io/chemius/json-ld/chemius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/chemius-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/chemius/plans/chemius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chemius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chemius/rate-limits/chemius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chemius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chemius/finops/chemius-finops.yml
  title: ''
  type: FinOps
  url: finops/chemius-finops.yml
- group: design
  href: https://artifacts.apis.io/chemius/conformance/chemius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chemius-conformance.yml
- group: auth
  href: https://artifacts.apis.io/chemius/conformance/chemius-conformance.yml
  title: ''
  type: Compliance
  url: conformance/chemius-conformance.yml
- group: design
  href: https://artifacts.apis.io/chemius/lifecycle/chemius-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chemius-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chemius/conventions/chemius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chemius-conventions.yml
- group: agent
  href: https://artifacts.apis.io/chemius/llms/chemius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chemius-llms.txt
- group: agent
  href: https://artifacts.apis.io/chemius/mcp/chemius-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/chemius-mcp.yml
- group: other
  title: Standards
  type: Standards
  url: ''
- group: company
  title: ''
  type: Blog
  url: https://www.chemius.net/blog/
- group: commercial
  href: https://artifacts.apis.io/chemius/terms/chemius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chemius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chemius/privacy/chemius-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chemius-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chemius/eligibility/chemius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chemius-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/chemius/data-license/chemius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chemius-data-license.yml
coverage:
  checked: '2026-09-05'
  detail: Chemius markets and separately prices seven APIs (SDS, TDS, ADR, Web Shop, Label, ERP, PDF at EUR 100-300 per month each) but publishes a reference for none of them - every per-API page ends at the call-to-action "Book a call & ask for the API documentation", so no contract, base URL, authentication scheme, parameter or error format is reachable without a sales conversation.
  evidence:
  - status: 200
    url: https://www.chemius.net/safety-data-sheet-api/
  - status: 200
    url: https://www.chemius.net/api/
  - status: 404
    url: https://www.chemius.net/openapi.json
  - status: 404
    url: https://www.chemius.net/.well-known/api-catalog
  - status: 404
    url: https://my.chemius.net/.well-known/agent-card.json
  reason: sales-gate
  state: gated
created: '2025-03-01'
description: 'Chemius is a cloud-based chemical compliance platform that automates Safety Data Sheet (SDS), Technical Data Sheet (TDS), and regulatory label creation in 38+ languages for organizations handling chemical products. The platform exposes an API suite covering SDS, TDS, ADR transport documentation, ERP integration, labels, web shop product data, and PDF generation, and offers AI-assisted authoring through the Chemius AI SDS assistant. Chemius is hosted in a data center the company describes as DIN ISO/IEC 27001-certified, and ships the EU CLP 1272/2008 regulatory region alongside REACH 1907/2006, detergents, aerosols, ADR and UFI/PCN support. US OSHA and a general GHS region are announced on the site as "Coming Soon" rather than shipped. Chemius sells seven named APIs as separately priced monthly add-ons but publishes no reference for any of them: every API page ends at "Book a call & ask for the API documentation".'
features:
- name: Automated SDS Authoring
- name: Multilingual Output (38+ Languages)
- name: Technical Data Sheets
- name: Regulatory Labels with QR Codes
- name: ADR Transport Documents
- name: AI SDS Assistant
- name: Version Control with Change Tracking
- name: Real-Time Compliance Monitoring
- name: UFI and Poison Centre Notifications
- name: Regulatory Dashboard
- name: ERP Integration
- name: Web Shop Product Feeds
- name: PDF Rendering
finops:
- has_sources: false
  method: generated
  name: Chemius Finops
  primary_unit: request
  service_category: API
  slug: chemius-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chemius.png
jsonld:
- class_count: 0
  name: Chemius Context
  property_count: 4
  slug: chemius-context
layout: provider
modified: '2026-09-05'
name: Chemius
nav: Providers
network: true
overview: 'Chemius is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include ADR, Artificial Intelligence, Chemicals, Chemists, and Compliance.


  The Chemius catalog on APIs.io includes 1 JSON-LD context.


  Chemius'' developer surface includes documentation, pricing, support, getting-started guide, signup flow, engineering blog, and 21 more developer resources.'
plans:
- name: Chemius Plans Pricing
  plan_count: 4
  slug: chemius-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Chemius Rate Limits
  slug: chemius-rate-limits
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 30.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 21
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 27.9
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 31.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chemius/chemius-2026-06-20T174256.png
security:
- kind: authentication
  name: Chemius Authentication
  slug: chemius-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Chemius Domain Security
  slug: chemius-domain-security
  summary_line: TLSv1.3 · DMARC
slug: chemius
tags:
- ADR
- Artificial Intelligence
- Chemicals
- Chemists
- Compliance
- GHS
- Hazard Communication
- Labels
- Reach
- Regulatory
- Research
- Safety Data Sheets
- Software-as-a-Service
- TDS
use_cases:
- name: SDS Authoring at Scale
- name: Multilingual Chemical Compliance
- name: Hazard Label Production
- name: ADR Shipment Documentation
- name: Poison Centre Notification Filing
- name: ERP-Driven Chemical Product Catalogs
- name: Customer-Facing SDS Portals
- name: Regulatory Change Monitoring
website: https://www.chemius.net/
---
