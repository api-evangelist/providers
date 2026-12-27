---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 9
apis:
- description: AAR's parts supply division distributes new and used aircraft and engine parts to commercial airlines, MROs, and government customers globally. Shipped and received 23 million commercial parts in FY20
  name: AAR Parts Supply
  slug: aar-parts-supply
- description: AAR provides airframe maintenance, repair, and overhaul (MRO) services as the leading North American MRO provider. Services cover complete airframe checks, structural repairs, modifications, and aircr
  name: AAR Airframe MRO
  slug: aar-airframe-mro
- description: AAR component MRO services provide comprehensive maintenance, repair, and overhaul for aircraft components, avionics, landing gear, and accessories for commercial and government aviation platforms.
  name: AAR Component MRO
  slug: aar-component-mro
- description: Trax is AAR's aviation software subsidiary, wholly owned since 2023. Its flagship eMRO is a browser-based, cloud-hosted aviation ERP unifying engineering, planning, production, inventory, quality, doc
  name: AAR Trax Aviation Software
  slug: aar-trax
- description: Aerostrat is AAR's maintenance planning software subsidiary, acquired in 2025 and run under Trax. Its flagship product Aerros is an ERP-agnostic solution for long-range maintenance scheduling, capacit
  name: AAR Aerostrat (Aerros)
  slug: aar-aerostrat
- description: Airinmar is AAR's aviation warranty management and components repair solution, providing warranty claim processing, repair order management, and vendor management for airlines and MRO organizations.
  name: AAR Airinmar Warranty and Claims
  slug: aar-airinmar
- description: AAR's government services division provides comprehensive maintenance and supply chain programs, shelters and sustainment systems, and aircraft parts and services to government and defense customers a
  name: AAR Government Services
  slug: aar-government-services
- description: The AAR PAARTS Store is AAR's online aviation parts storefront, running on Adobe Commerce (Magento 2). It exposes the platform's standard REST webapi at https://shop.aarcorp.com/rest/V1/ and a SOAP en
  name: AAR PAARTS Store Commerce API
  slug: aar-paarts-store
- description: Airvoyant is AAR's AI-driven parts procurement platform, launched April 2026 with Delta Air Lines and Air Canada as early adopters and AWS as its agentic-AI technology partner. It connects buyers to t
  name: AAR Airvoyant
  slug: aar-airvoyant
artifact_total: 31
common:
- group: commercial
  href: https://artifacts.apis.io/aar/finops/aar-finops.yml
  title: ''
  type: FinOps
  url: finops/aar-finops.yml
- group: auth
  href: https://artifacts.apis.io/aar/security/aar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aar-corp
- group: company
  title: ''
  type: Website
  url: https://www.aarcorp.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aarcorp.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aarcorp.com/en/terms-and-conditions/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.aarcorp.com/en/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.aarcorp.com/en/newsroom/press-releases/
- group: auth
  title: ''
  type: Compliance
  url: https://www.aarcorp.com/en/about/certifications/
- group: design
  href: https://artifacts.apis.io/aar/conformance/aar-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aar-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aar/authentication/aar-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aar-authentication.yml
- group: design
  href: https://artifacts.apis.io/aar/errors/aar-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aar-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aar/conventions/aar-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aar-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/aar/plans/aar-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aar-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aar/rate-limits/aar-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aar-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/aar/llms/aar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aar-llms.txt
- group: commercial
  href: https://artifacts.apis.io/aar/terms/aar-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aar-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aar/privacy/aar-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aar-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aar/compliance/aar-compliance.yml
  title: ''
  type: Attestations
  url: compliance/aar-compliance.yml
- group: other
  href: https://artifacts.apis.io/aar/eligibility/aar-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aar-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aar/data-license/aar-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aar-data-license.yml
created: '2026-04-19'
description: 'AAR CORP. (NYSE: AIR) is a global aerospace and defense aftermarket solutions company and the number one aviation maintenance, repair and overhaul (MRO) provider in North America. It supplies new and used airframe and engine parts, performs airframe and component MRO, runs expeditionary and sustainment programs for government and defense customers on five continents, and operates four aviation software businesses — Trax (eMRO/eMobility aviation ERP), Aerostrat (Aerros maintenance scheduling), Airvoyant (AI-driven parts procurement, launched April 2026) and Airinmar (component repair and warranty management) — whose software covers more than 10,000 aircraft. AAR publishes no developer program, no API reference and no machine-readable contract; its only anonymously reachable API surface is the undocumented Adobe Commerce webapi behind the AAR PAARTS Store at shop.aarcorp.com/rest/V1/.'
features:
- description: Global distribution of new and used aircraft and engine parts for commercial and government aviation platforms with 23 million parts processed annually.
  name: Aircraft Parts Distribution
- description: North America's leading airframe maintenance, repair, and overhaul services including full structural checks, modifications, and aircraft painting.
  name: Airframe MRO
- description: Comprehensive component, avionics, and landing gear maintenance and repair services for commercial and military aviation.
  name: Component MRO
- description: Integrated aviation maintenance management software covering fleet management, maintenance tracking, inventory, and regulatory compliance.
  name: Trax MRO Software
- description: Aviation supply chain software for inventory optimization, demand forecasting, and procurement automation.
  name: Aerostrat Parts Management
- description: Warranty claim processing and components repair management software for airlines and MRO organizations.
  name: Airinmar Warranty Management
- description: Defense and government aviation services including maintenance programs, shelter systems, and supply chain support in over 20 countries.
  name: Government Expeditionary Services
finops:
- has_sources: true
  method: generated
  name: AAR Finops
  primary_unit: ''
  service_category: Aerospace / MRO
  slug: aar-finops
  template: false
image: /assets/icons/aar.png
integrations:
- description: Direct partnerships with major commercial airlines for MRO contracts, parts supply, and software implementation.
  name: Airlines and Commercial Operators
- description: Contracts with US and international government defense agencies for aircraft sustainment and supply chain services.
  name: Government and Defense Agencies
- description: Regulatory approvals and compliance integration with FAA, EASA, and other civil aviation authority regulatory frameworks.
  name: FAA and EASA
- description: Authorized maintenance and parts relationships with major aircraft OEMs including Boeing, Airbus, and engine manufacturers.
  name: OEM Partnerships
layout: provider
modified: '2026-08-29'
name: AAR
nav: Providers
network: true
overview: 'AAR is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Aviation, MRO, Aerospace, Defense, and Parts Supply.


  AAR''s developer surface includes support, engineering blog, authentication, and 18 more developer resources.'
plans:
- name: AAR Plans Pricing
  plan_count: 1
  slug: aar-plans-pricing
press:
- date: ''
  title: AAR is excited to announce the launch of Airvoyant, an AI- ...
  url: https://www.instagram.com/p/DXZDtFaCleM/
- date: ''
  title: AAR launches Airvoyant℠, an AI-driven procurement ...
  url: https://www.prnewswire.com/news-releases/aar-launches-airvoyant-an-ai-driven-procurement-platform-for-airlines-and-mros-302748577.html
- date: ''
  title: AAR launches Airvoyant AI buying platform for airlines
  url: https://www.stocktitan.net/news/AIR/aar-launches-airvoyant-sm-an-ai-driven-procurement-platform-for-eyurv106zf5r.html
- date: ''
  title: News & Events | AAR
  url: https://www.aar.org/news/
- date: ''
  title: After-Action Review for AI (AAR/AI)
  url: https://dl.acm.org/doi/10.1145/3453173
random_paper: 28
rate_limits:
- limit_count: 1
  name: AAR Rate Limits
  slug: aar-rate-limits
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 13.3
      score: 24.4
      weight: 0.15
    base: 23.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.59
  coverage:
    artifact_dirs: 23
    catalog_earned: 51.0
    catalog_earned_first_party: 16.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 62.5
    operational_transparency: 19.0
  previous_composite: 25.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aar/aar-2026-06-20T162956.png
security:
- kind: authentication
  name: AAR Authentication
  slug: aar-authentication
  summary_line: http-bearer · 1 scheme
- kind: domain-security
  name: AAR Domain Security
  slug: aar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aar
tags:
- Aviation
- MRO
- Aerospace
- Defense
- Parts Supply
- Maintenance
- Government
- Aviation Software
- Supply Chain
- E-Commerce
- Fortune 1000
use_cases:
- description: Commercial airlines outsourcing airframe and component maintenance to AAR for cost-effective, FAA/EASA-approved maintenance programs.
  name: Commercial Airline MRO
- description: Airlines and MROs sourcing new and used aircraft parts through AAR's global parts distribution network for aircraft-on-ground (AOG) situations.
  name: Aviation Parts Sourcing
- description: Airlines and MROs implementing Trax MRO software for end-to-end aircraft maintenance management, inventory control, and compliance reporting.
  name: Fleet Management Software
- description: Defense agencies contracting AAR for aircraft maintenance, supply chain, and expeditionary sustainment programs in deployed environments.
  name: Government Aircraft Sustainment
- description: Airlines using Airinmar to streamline warranty claim submissions, track repair orders, and manage vendor relationships for component warranties.
  name: Warranty Claims Processing
- description: MRO organizations using Aerostrat to optimize parts inventory levels, reduce carrying costs, and improve procurement efficiency.
  name: Supply Chain Optimization
website: https://www.aarcorp.com
---
