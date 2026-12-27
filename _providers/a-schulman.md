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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: High-performance plastic compounds, composites, masterbatches, and specialty powders for automotive, packaging, electronics, agriculture, and consumer goods applications. Products include engineered c
  name: A. Schulman Product Catalog
  slug: a-schulman-product-catalog
- description: Technical support, materials testing, product development, and application engineering services for manufacturers using high-performance plastic compounds and composites. Includes formulation customiz
  name: A. Schulman Technical Services
  slug: a-schulman-technical-services
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/a-schulman/plans/a-schulman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/a-schulman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/a-schulman/rate-limits/a-schulman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/a-schulman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/a-schulman/finops/a-schulman-finops.yml
  title: ''
  type: FinOps
  url: finops/a-schulman-finops.yml
- group: other
  title: LyondellBasell
  type: ParentCompany
  url: https://apis.io/providers/lyondellbasell/
- group: agent
  href: https://artifacts.apis.io/a-schulman/llms/a-schulman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/a-schulman-llms.txt
- group: auth
  href: https://artifacts.apis.io/a-schulman/security/a-schulman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/a-schulman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lyondellbasell-aschulman
coverage:
  checked: '2026-08-29'
  detail: A. Schulman was acquired by LyondellBasell in 2018 and fully absorbed into its Advanced Polymer Solutions division; the legacy aschulman.com domain still resolves but refuses TLS entirely and serves a bare IIS "Not Found" page over HTTP, so there is no A. Schulman surface of any kind left to read.
  evidence:
  - status: 404
    url: http://www.aschulman.com/
  - status: 0
    url: https://www.aschulman.com/
  - status: 404
    url: https://www.lyondellbasell.com/.well-known/api-catalog
  - status: 200
    url: https://lyb.customerxpress.com/
  reason: defunct
  state: none
created: '2026-04-19'
description: A. Schulman was a global supplier of high-performance plastic compounds, composites, and powders used by manufacturers across packaging, automotive, electronics, and consumer goods industries. The company was acquired by LyondellBasell in 2018 and now operates as the Advanced Polymer Solutions division, continuing to supply engineered plastics, masterbatches, compounds, and specialty powders to global manufacturers.
features:
- description: High-performance plastic compounds engineered for specific application requirements across automotive, packaging, electronics, and consumer goods.
  name: Plastic Compounds
- description: Color and additive masterbatches for consistent colorization and functional enhancement of plastic products during manufacturing.
  name: Masterbatches
- description: Advanced fiber-reinforced and specialty composites for structural and functional applications in automotive and industrial markets.
  name: Composites
- description: Fine plastic powders for rotomolding, powder coatings, and other specialized manufacturing processes.
  name: Specialty Powders
- description: Custom compound formulation services to meet specific mechanical, thermal, and processing requirements for unique applications.
  name: Custom Formulation
- description: Manufacturing facilities across North America, Europe, and Asia providing global supply chain coverage for multinational customers.
  name: Global Manufacturing
finops:
- has_sources: true
  method: generated
  name: A. Schulman Finops
  primary_unit: ''
  service_category: Industrial / Chemicals
  slug: a-schulman-finops
  template: false
image: /assets/icons/a-schulman.png
integrations:
- description: A. Schulman operations now integrated into LyondellBasell's Advanced Polymer Solutions division following the 2018 acquisition.
  name: LyondellBasell Advanced Polymer Solutions
- description: Extensive distribution partnerships for delivery of plastic compounds and masterbatches to manufacturers globally.
  name: Global Distribution Network
layout: provider
modified: '2026-09-15'
name: A. Schulman
nav: Providers
network: true
overview: A. Schulman is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Plastics, Polymers, Manufacturing, Chemicals, and Automotive.
plans:
- name: A. Schulman Plans Pricing
  plan_count: 1
  slug: a-schulman-plans-pricing
press:
- date: ''
  title: Articles by Kevin A. Schulman's Profile
  url: https://muckrack.com/kevin-a-schulman/articles
- date: ''
  title: LyondellBasell Completes Acquisition of A. Schulman, Inc.
  url: https://www.prnewswire.com/news-releases/lyondellbasell-completes-acquisition-of-a-schulman-inc-300700108.html
- date: ''
  title: Leveraging physiology and artificial intelligence to deliver ...
  url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10390055/
- date: ''
  title: Application of artificial intelligence chatbots, including ...
  url: https://www.jeehp.org/DOIx.php?id=10.3352/jeehp.2023.20.38
- date: ''
  title: Kevin A. Schulman | Stanford Graduate School of Business
  url: https://www.gsb.stanford.edu/faculty-research/faculty/kevin-schulman
random_paper: 1
rate_limits:
- limit_count: 1
  name: A. Schulman Rate Limits
  slug: a-schulman-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/a-schulman/a-schulman-2026-10-11T134835.png
security:
- kind: domain-security
  name: A. Schulman Domain Security
  slug: a-schulman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: a-schulman
tags:
- Plastics
- Polymers
- Manufacturing
- Chemicals
- Automotive
- Packaging
- Electronics
- Defunct
use_cases:
- description: Lightweight, high-strength plastic compounds for interior and exterior automotive components, replacing metals to reduce vehicle weight.
  name: Automotive Parts Manufacturing
- description: Specialized polymer compounds for flexible packaging films, pouches, and containers in food, pharmaceutical, and consumer goods markets.
  name: Flexible Packaging
- description: Flame-retardant, EMI-shielding, and thermally conductive compounds for electronic device housings and components.
  name: Electronics Enclosures
- description: Specialty polyethylene compounds for greenhouse films, mulch films, and agricultural packaging applications.
  name: Agricultural Films
- description: Color masterbatches enabling consistent, cost-effective coloring of plastic consumer products during injection molding and extrusion.
  name: Consumer Products Coloring
---
