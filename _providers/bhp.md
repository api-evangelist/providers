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
api_count: 0
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/bhp/hosts/bhp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bhp-hosts.yml
- group: other
  href: https://artifacts.apis.io/bhp/vendors/bhp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bhp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bhp/security/bhp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bhp-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bhp
- group: company
  title: ''
  type: Website
  url: https://www.bhp.com/
- group: other
  title: ''
  type: Suppliers
  url: https://www.bhp.com/suppliers
- group: other
  title: ''
  type: LocalBuying
  url: https://www.bhp.com/suppliers/local-buying-program
- group: other
  title: ''
  type: Customers
  url: https://www.bhp.com/about/our-businesses
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.bhp.com/investors
- group: other
  title: ''
  type: Sustainability
  url: https://www.bhp.com/sustainability
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bhp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bhp.com/legal-disclaimer
- group: operate
  title: ''
  type: Contact
  url: https://www.bhp.com/contact
- group: auth
  title: ''
  type: Compliance
  url: ''
created: '2026-05-05'
description: BHP is one of the world's largest mining companies, headquartered in Melbourne, Australia. BHP does not publish a public developer portal; integration is delivered through enterprise procurement systems for tier-1 and tier-2 suppliers, charter and shipping data exchanges for commodity logistics, and standard commodity-trading and assay data exchange formats with customers and exchanges (LME, SHFE).
features:
- description: BHP's procurement platform supports supplier registration, prequalification, RFP responses, purchase orders, ASNs, and invoicing for tier-1 and tier-2 suppliers.
  name: Procurement and Supplier Integration
- description: BHP's Local Buying Program connects small regional suppliers with BHP sites via a managed portal.
  name: Local Buying Program
- description: Shipment, charter, and assay data for iron ore, copper concentrate, and other commodities are exchanged with carriers, ports, and customers via private channels.
  name: Commodity Logistics
- description: BHP publishes climate, water, biodiversity, and tailings disclosures aligned with TCFD, GRI, and the Global Industry Standard on Tailings Management.
  name: ESG and Sustainability Disclosures
- description: ASX, LSE, NYSE, and JSE listings drive regulated disclosure and shareholder communications.
  name: Investor and Market Communications
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bhp.png
layout: provider
modified: '2026-10-20'
name: BHP
nav: Providers
network: true
overview: BHP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Resources, Commodities, Iron Ore, and Copper.
random_paper: 34
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bhp/bhp-2026-06-20T173224.png
security:
- kind: domain-security
  name: BHP Domain Security
  slug: bhp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bhp
tags:
- Mining
- Resources
- Commodities
- Iron Ore
- Copper
use_cases:
- description: Tier-1 and tier-2 suppliers register with BHP and exchange commercial documents through the procurement portal.
  name: Supplier Onboarding and Procurement
- description: Customers (steel mills, smelters, traders) coordinate shipments, assays, demurrage, and settlements with BHP via private commercial channels.
  name: Commodity Sales and Logistics
- description: Operating joint ventures (e.g. Escondida, Antamina, Samarco) exchange operational and financial data with BHP and other JV partners.
  name: Joint Venture Operations
- description: BHP integrates operational, environmental, and tailings monitoring data into Global Industry Standard on Tailings Management disclosures.
  name: Tailings and Environmental Monitoring
website: https://www.bhp.com/
---
