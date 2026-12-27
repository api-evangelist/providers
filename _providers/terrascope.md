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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/terrascope/security/terrascope-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terrascope-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.terrascope.com
- group: other
  title: ''
  type: Platform
  url: https://www.terrascope.com/platform
- group: other
  title: ''
  type: Solutions
  url: https://www.terrascope.com/solutions
- group: commercial
  title: ''
  type: Pricing
  url: https://www.terrascope.com/pricing
- group: other
  title: ''
  type: CaseStudies
  url: https://www.terrascope.com/casestudies
- group: company
  title: ''
  type: Blog
  url: https://www.terrascope.com/blog
- group: company
  title: ''
  type: About
  url: https://www.terrascope.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.terrascope.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.terrascope.com/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.terrascope.com
- group: company
  title: ''
  type: LinkedIn
  url: https://sg.linkedin.com/company/terrascope-climatetech
- group: build
  title: ''
  type: GitHub
  url: https://github.com/terrascope
- group: other
  href: https://artifacts.apis.io/terrascope/compliance/terrascope-compliance.yml
  title: ''
  type: Attestations
  url: compliance/terrascope-compliance.yml
created: '2026-05-25'
description: 'Terrascope is a Singapore-headquartered climate-tech and sustainability software company building an enterprise carbon measurement, management, and decarbonization platform. Launched in 2022 after being incubated and spun out of Olam Group (a Temasek-linked Singapore agribusiness), and led by former Google and AWS executive Felipe Daguila, Terrascope serves large food, agriculture, retail, and manufacturing enterprises that need to quantify Scope 1, 2, and 3 emissions across their operations, products, and supply chains. The platform centers on four core modules: Corporate Carbon Footprint (CCF) for organization-level inventories, Product Carbon Footprint (PCF) for product-level lifecycle emissions, Supplier Engagement for Scope 3 primary-data collection, and Climate Reporting for audit-ready disclosure. Terrascope''s differentiator is its AI-assisted data ingestion layer (built on Amazon Bedrock) that reduces measurement cycles by roughly 80% versus manual baselines, intelligent
  emissions factor matching with FLAG (Forestry, Land, and Agriculture) breakdowns, data gap-filling claiming 92% accuracy versus supplier data, and a curated library of over 20,000 decarbonization best practices used to power what-if scenario modeling and ROI-ranked recommendations. The platform supports the GHG Protocol (including Land Sector and Removals guidance), SBTi FLAG, CDP (Terrascope is a CDP Gold Accredited software provider), TCFD, California SB253, and Australia''s S2 climate disclosure regimes. Notable customers include Kellanova, Princes Group, iNova Pharmaceuticals, Mandai Wildlife Group, Olam Food Ingredients, Tetra Pak, Mitsubishi, Japan Tobacco, and Kagome. Investors include Olam Group and Plug and Play Tech Center. Terrascope is delivered as a closed enterprise SaaS — there is no publicly documented developer API, OpenAPI specification, SDK, CLI, or open-source release. The github.com/terrascope organization exists but has no public repositories, and docs.terrascope.com
  is not publicly resolvable. Integration with customer ERP, procurement, and energy systems is handled through bespoke implementation engagements rather than self-serve developer onboarding.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terrascope.png
layout: provider
modified: '2026-05-25'
name: Terrascope
nav: Providers
network: true
overview: 'Terrascope is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sustainability, Carbon Accounting, Carbon Management, Climate Tech, and Decarbonization.


  Terrascope''s developer surface includes pricing, engineering blog, GitHub presence, and 11 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 9.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.57
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/terrascope/terrascope-2026-06-20T195134.png
security:
- kind: domain-security
  name: Terrascope Domain Security
  slug: terrascope-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: terrascope
tags:
- Sustainability
- Carbon Accounting
- Carbon Management
- Climate Tech
- Decarbonization
- Greenhouse Gas Emissions
- Scope 3
- ESG
- GHG Protocol
- CDP
- SBTi
- Flag
- TCFD
- CSRD
- Climate Reporting
- Product Carbon Footprint
- Corporate Carbon Footprint
- Supplier Engagement
- Artificial Intelligence
- Amazon Bedrock
- Food And Agriculture
- Supply Chain
- Singapore
- Enterprise Saas
website: https://www.terrascope.com
---
