---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
- description: Carlisle Construction Materials and Carlisle's other operating segments exchange purchase orders, acknowledgments, advance ship notices, and invoices with distributors, retailers, and large contractor
  name: Carlisle EDI Trading Partner Integration
  slug: edi-trading-partner
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/carlisle/plans/carlisle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carlisle-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carlisle/rate-limits/carlisle-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carlisle-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carlisle/finops/carlisle-finops.yml
  title: ''
  type: FinOps
  url: finops/carlisle-finops.yml
- group: auth
  href: https://artifacts.apis.io/carlisle/security/carlisle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carlisle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carlisle.com/
- group: other
  title: ''
  type: Businesses
  url: https://www.carlisle.com/our-businesses/default.aspx
- group: other
  title: ''
  type: Construction Materials
  url: https://www.carlisleconstructionmaterials.com/
- group: other
  title: ''
  type: SynTec Systems
  url: https://www.carlislesyntec.com/
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.carlisle.com/
- group: company
  title: ''
  type: Careers
  url: https://careers.carlisle.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.carlisle.com/contact-us/default.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carlisle.com/privacy-policy/default.aspx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carlisle.com/terms-of-use/default.aspx
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carlisle-companies-incorporated/
- group: other
  title: ''
  type: ProductPage
  url: https://customersuccesslogin.com
created: '2026-03-23'
description: 'Carlisle Companies Incorporated (NYSE: CSL) is a global diversified manufacturer of highly engineered building envelope products and solutions, serving commercial and residential construction, insulation, roofing, waterproofing, and specialty markets. Carlisle''s primary operating segment is Carlisle Construction Materials (CCM), which includes brands such as Carlisle SynTec Systems, Hunter Panels, Henry Company, MB Technology, and WIP Industrial. Carlisle does not publish a public developer API; distributors and direct contractors transact through the Carlisle Customer Success Portal, and commercial trading partners integrate with Carlisle using standard X12 EDI transactions (850, 855, 856, 810) over AS2/SFTP.'
finops:
- has_sources: false
  method: generated
  name: Carlisle Companies Finops
  primary_unit: request
  service_category: API
  slug: carlisle-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carlisle.png
layout: provider
modified: '2026-07-25'
name: Carlisle Companies
nav: Providers
network: true
overview: Carlisle Companies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Building Envelope, Building Products, Construction, Contractor Portal, and Distributor.
plans:
- name: Carlisle Companies Plans Pricing
  plan_count: 3
  slug: carlisle-plans-pricing
press:
- date: ''
  title: Pennsylvania Data Center Partners and PowerHouse ...
  url: https://www.americanrepartners.com/news/pennsylvania-data-center-partners-and-powerhouse-data-centers-launch-joint-venture-to-build-next-gen-1-35-gw-hyperscale-data-center-campus-in-carlisle-pennsylvania
- date: ''
  title: Nvidia and Microsoft Back AI for Genomic Data | Mike Carlisle ...
  url: https://www.linkedin.com/posts/carlislemike_ai-artificialintelligence-intelligence-activity-7416615564543983616-RM2I
- date: ''
  title: Our Stories
  url: https://www.carlisle.com/our-stories/our-stories-archive/our-stories/2025/Carlisle-Companies-is-helping-bridge-the-gap-between-energy-capacity-and-growing-energy-demand-in-the-U-S-/default.aspx
- date: ''
  title: Artificial Intelligence Task Force (AITF) 90 Day Update
  url: https://www.dhs.gov/sites/default/files/2024-05/24_02_14_sec_signed_ai_task_force_memo_508.pdf.pdf
- date: ''
  title: Ducker Carlisle Adds Data and AI Services to Help Clients ...
  url: https://www.prnewswire.com/news-releases/ducker-carlisle-adds-data-and-ai-services-to-help-clients-accelerate-growth-302309287.html
random_paper: 7
rate_limits:
- limit_count: 5
  name: Carlisle Companies Rate Limits
  slug: carlisle-rate-limits
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 7.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 9
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carlisle/carlisle-2026-07-25T204623.png
security:
- kind: domain-security
  name: Carlisle Companies Domain Security
  slug: carlisle-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: carlisle
tags:
- Building Envelope
- Building Products
- Construction
- Contractor Portal
- Distributor
- EDI
- Insulation
- Manufacturing
- Roofing
- Waterproofing
- Fortune 1000
website: https://www.carlisle.com/
---
