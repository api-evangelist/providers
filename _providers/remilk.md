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
  href: https://artifacts.apis.io/remilk/security/remilk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/remilk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.remilk.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.remilk.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.remilk.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.remilk.com/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/remilk
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/remilk-stock
coverage:
  checked: '2026-08-26'
  detail: Remilk sells a precision-fermented milk protein and the consumer dairy products made from it, so there is nothing to expose as an API — www.remilk.com is an eight-page Webflow marketing site (Our Mission, Science, Gains, Remilk Cares, Careers, Newsroom, Contact Us) whose only non-404 machine-readable path is a zero-byte robots.txt, every /.well-known/* path returns Webflow's "Invalid .well-known request" 404, and api./dev./docs./developer./app./platform./ mcp./portal.remilk.com do not resolve in DNS at all.
  evidence:
  - status: 200
    url: https://www.remilk.com/
  - status: 404
    url: https://www.remilk.com/openapi.json
  - status: 404
    url: https://www.remilk.com/graphql
  - status: 404
    url: https://www.remilk.com/llms.txt
  - status: 404
    url: https://www.remilk.com/.well-known/agent-card.json
  - status: 404
    url: https://www.remilk.com/.well-known/security.txt
  - status: 200
    url: https://www.remilk.com/robots.txt
  - status: 0
    url: https://api.remilk.com/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Remilk is a food-technology company, founded in 2019 by Aviv Wolff and Ori Cohavi and headquartered in Rehovot, Israel, that produces animal-free dairy proteins by precision fermentation. The company inserts the gene that codes for a cow milk protein into a yeast strain from the same family used in brewing and baking, ferments it at scale, and harvests a milk protein it describes as identical to the bovine original but free of lactose, cholesterol, hormones and antibiotics; the protein is then formulated with non-animal fat and sugar, vitamins and minerals into finished dairy products. Remilk has raised more than $150M, and was the first company to win regulatory clearance for a precision-fermented dairy protein in Israel, with subsequent clearances in Singapore, the United States (GRAS) and Canada. In November 2025 it commercialised the ingredient with Gad Dairies, Israel''s fourth-largest dairy company, launching "The New Milk" barista and retail line, and it has publicly
  paused its plan to build what would have been the world''s largest precision fermentation facility in Denmark. Remilk sells a food ingredient and consumer dairy products, not software: it operates no developer program, publishes no API, SDK, or machine-readable specification, and maintains no public source-code organization.'
layout: provider
modified: '2026-08-26'
name: Remilk
nav: Providers
network: true
overview: Remilk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Technology, Precision Fermentation, Biotechnology, and Alternative Proteins.
random_paper: 4
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.87
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/remilk/remilk-2026-09-02T153341.png
security:
- kind: domain-security
  name: Remilk Domain Security
  slug: remilk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: remilk
tags:
- Company
- Food Technology
- Precision Fermentation
- Biotechnology
- Alternative Proteins
- Dairy
- Ingredients
- Synthetic Biology
- Sustainability
- Consumer Packaged Goods
website: https://www.remilk.com/
---
