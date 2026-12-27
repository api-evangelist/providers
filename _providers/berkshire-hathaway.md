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
    event_surface_described: documented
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The BNSF API Center provides customer APIs for programmatic integration with BNSF Railway freight shipping operations. APIs enable real-time shipment tracing, intermodal hub operations, pricing and ra
  name: BNSF Railway API
  slug: bnsf-api
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/berkshire-hathaway/security/berkshire-hathaway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/berkshire-hathaway-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/berkshire-hathaway
- group: company
  title: ''
  type: Website
  url: https://www.berkshirehathaway.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.berkshirehathaway.com/news/2026news.html
- group: company
  title: Annual & Interim Reports
  type: InvestorRelations
  url: https://www.berkshirehathaway.com/reports.html
- group: other
  title: Corporate Governance
  type: Governance
  url: https://www.berkshirehathaway.com/govern/govern.html
- group: build
  title: ''
  type: CodeOfConduct
  url: https://www.berkshirehathaway.com/govern/code.html
- group: other
  title: ''
  type: Sustainability
  url: https://www.berkshirehathaway.com/sustainability/sustainabilityintro.html
- group: commercial
  title: Legal Disclaimer
  type: TermsOfService
  url: https://www.berkshirehathaway.com/disclaimer.html
- group: agent
  href: https://artifacts.apis.io/berkshire-hathaway/well-known/berkshire-hathaway-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/berkshire-hathaway-well-known.yml
- group: other
  href: https://artifacts.apis.io/berkshire-hathaway/regulatory/berkshire-hathaway-regulatory-posture.yml
  title: ''
  type: RegulatoryPosture
  url: regulatory/berkshire-hathaway-regulatory-posture.yml
- group: agent
  href: https://artifacts.apis.io/berkshire-hathaway/llms/berkshire-hathaway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/berkshire-hathaway-llms.txt
- group: commercial
  href: https://artifacts.apis.io/berkshire-hathaway/plans/berkshire-hathaway-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/berkshire-hathaway-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/berkshire-hathaway/rate-limits/berkshire-hathaway-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/berkshire-hathaway-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/berkshire-hathaway/finops/berkshire-hathaway-finops.yml
  title: ''
  type: FinOps
  url: finops/berkshire-hathaway-finops.yml
- group: other
  title: BNSF Railway
  type: Subsidiary
  url: https://apis.io/providers/bnsf/
- group: other
  title: GEICO
  type: Subsidiary
  url: https://apis.io/providers/geico/
- group: other
  title: Precision Castparts Corp.
  type: Subsidiary
  url: https://apis.io/providers/precision-castparts/
- group: other
  title: International Dairy Queen
  type: Subsidiary
  url: https://apis.io/providers/dairyqueen/
- group: other
  title: Alleghany Corporation
  type: Subsidiary
  url: https://apis.io/providers/alleghany/
- group: company
  title: Links to Berkshire Operating Companies
  type: About
  url: https://www.berkshirehathaway.com/subs/sublinks.html
- group: commercial
  href: https://artifacts.apis.io/berkshire-hathaway/terms/berkshire-hathaway-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/berkshire-hathaway-terms-of-service.yml
created: '2026-03-21'
description: Berkshire Hathaway is a multinational conglomerate holding company headquartered in Omaha, Nebraska. The company's diversified subsidiaries span insurance (GEICO, Berkshire Hathaway Specialty Insurance, National Indemnity), freight rail transportation (BNSF Railway), utilities and energy (Berkshire Hathaway Energy), manufacturing (Precision Castparts, Iscar), wholesale distribution (McLane Company), and services and retailing. BNSF Railway, one of North America's largest freight rail networks, operates a public API Center providing customer APIs for shipment tracking, pricing, scheduling, and waybill management.
features:
- description: BNSF Railway operates one of North America's largest freight rail networks, transporting consumer goods, agricultural products, industrial materials, coal, and intermodal containers across 32,500 route miles in 28 states and 3 Canadian provinces.
  name: BNSF Freight Rail Network
- description: Berkshire Hathaway's insurance operations include GEICO (auto insurance), Berkshire Hathaway Specialty Insurance, National Indemnity, General Re, and MedPro Group, providing insurance and reinsurance across personal and commercial lines.
  name: Insurance Operations
- description: Berkshire Hathaway Energy operates regulated electric and natural gas utilities, pipelines, and renewable energy facilities across the United States, United Kingdom, Canada, and Australia.
  name: Energy and Utilities
- description: Manufacturing subsidiaries include Precision Castparts (aerospace components), Iscar (cutting tools), Marmon Group (industrial products), and Lubrizol (specialty chemicals).
  name: Manufacturing and Industrial
- description: McLane Company provides wholesale distribution of grocery and foodservice products to retail and restaurant customers across the United States.
  name: Wholesale Distribution
finops:
- has_sources: false
  method: generated
  name: Berkshire Hathaway Finops
  primary_unit: request
  service_category: API
  slug: berkshire-hathaway-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/berkshire-hathaway.png
integrations:
- description: BNSF APIs integrate with TMS platforms used by shippers and third-party logistics providers to automate freight booking, tracking, and documentation within existing supply chain workflows.
  name: Transportation Management Systems
- description: BNSF customer APIs enable direct integration with ERP and procurement systems to automate freight cost management, scheduling, and shipment visibility without manual portal access.
  name: Enterprise Resource Planning
layout: provider
modified: '2026-09-19'
name: Berkshire Hathaway
nav: Providers
network: true
overview: Berkshire Hathaway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Conglomerate, Energy, Finance, Freight Rail, and Insurance.
plans:
- name: Berkshire Hathaway Plans Pricing
  plan_count: 0
  slug: berkshire-hathaway-plans-pricing
press:
- date: ''
  title: Greg Abel said at the 2026 Berkshire Hathaway annual ...
  url: https://www.facebook.com/cnbc/posts/greg-abel-said-at-the-2026-berkshire-hathaway-annual-shareholders-meeting-that-t/1361201429214580/
- date: ''
  title: 'Berkshire Hathaway Uses AI Agents: 10 Ways to ...'
  url: https://www.klover.ai/berkshire-hathaway-uses-ai-agents-10-ways-to-use-ai-in-depth-analysis-2025/
- date: ''
  title: Berkshire Hathaway Takes Reserved Stance on Artificial ...
  url: https://www.linkedin.com/posts/cnbc_berkshire-annual-meeting-live-warren-buffetts-activity-7456363880903176192-fOVM
- date: ''
  title: Why Buffett's Alphabet Bet Raises AI Cycle Questions
  url: https://www.vantagemarkets.com/en/academy/buffett-alphabet-ai-cycle-analysis/
- date: ''
  title: 'Berkshire Hathaway Specialty''s Mirza: How Generative AI ...'
  url: https://www.ambest.com/video/MediaArchive.aspx?lid=1068187747001&vid=6341117189112
random_paper: 19
rate_limits:
- limit_count: 3
  name: Berkshire Hathaway Rate Limits
  slug: berkshire-hathaway-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 13.2
      score: 5.0
      weight: 0.15
    base: 24.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.78
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 5.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/berkshire-hathaway/berkshire-hathaway-2026-06-20T173143.png
security:
- kind: domain-security
  name: Berkshire Hathaway Domain Security
  slug: berkshire-hathaway-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: berkshire-hathaway
tags:
- Conglomerate
- Energy
- Finance
- Freight Rail
- Insurance
- Investment
- Manufacturing
- Retail
- Utilities
- Fortune 100
use_cases:
- description: Shippers and logistics providers integrate the BNSF API to display real-time freight tracking in their transportation management systems and customer-facing applications.
  name: Freight Shipment Tracking
- description: Customers use the BNSF pricing and schedules APIs to obtain freight rates, compare transit times, and automate rate shopping in procurement and logistics workflows.
  name: Freight Pricing and Scheduling
- description: Shippers submit bills of lading and retrieve waybill information programmatically through the BNSF Waybill Management API to reduce manual data entry and streamline freight documentation.
  name: Waybill Submission
- description: Intermodal customers access container and trailer status, storage location, and driver pickup/delivery details at BNSF intermodal facilities through the Hub Operations API.
  name: Intermodal Hub Operations
website: https://www.berkshirehathaway.com
---
