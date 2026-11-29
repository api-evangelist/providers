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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/agriconomie/security/agriconomie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agriconomie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.agryco.com/
- group: company
  title: ''
  type: Blog
  url: https://www.agryco.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.agryco.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.agryco.com/publi/foire-aux-questions
- group: start
  title: ''
  type: Login
  url: https://www.agryco.com/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.agryco.com/publi/conditions-generales-vente
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agryco.com/publi/politique-de-confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.agryco.com/publi/mentions-legales
- group: company
  title: ''
  type: LinkedIn
  url: https://fr.linkedin.com/company/agryco-france
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Agryco_com
coverage:
  checked: '2026-08-06'
  detail: 'Agryco (ex-Agriconomie) runs a real engineering stack — api.agriconomie.com is a live nginx origin — but it is closed: every anonymous path on it 404s, the storefront''s only API prefix is Disallow''d in the site''s own robots.txt, and agryco.com publishes no developer portal, API reference, SDK, llms.txt or .well-known document of any kind.'
  evidence:
  - status: 404
    url: https://api.agriconomie.com/openapi.json
  - status: 404
    url: https://api.agriconomie.com/graphql
  - status: 404
    url: https://www.agryco.com/llms.txt
  - status: 404
    url: https://www.agryco.com/.well-known/agent-card.json
  - status: 200
    url: https://www.agryco.com/robots.txt
  reason: no-developer-program
  state: none
created: '2026-08-06'
description: 'Agryco — trading as Agriconomie until its September 2024 rebrand — is a French online marketplace and e-commerce platform that sells agricultural supplies direct to farmers: mineral, organic and foliar fertilizers, conventional and organic seeds, phytosanitary products, animal nutrition and livestock equipment, plus tractor, spraying, harvesting and soil-working spare parts. Founded in 2014 by Clement Le Fournis, Dinh Nguyen and Paolin Pascot, the company operates a one-stop procurement site for professional farmers across France, Belgium, Germany, Spain and Italy, wrapping the catalog in advisory services (agronomy experts on the phone six days a week), fertilizer blending, equipment valuation and 60-day payment terms. It raised a EUR 60 million Series B in 2022 co-led by Treis Group, Temasek and Aliment Capital with Eurazeo participating, and publishes the Agrycomag technical magazine at agryco.com/blog. Agryco is an end-user commerce product: as of this profile it publishes
  no public developer program, API reference, SDK or machine-readable specification.'
image: https://www.agryco.com/assets/images/front-fr/layout/logo.png
layout: provider
modified: '2026-08-06'
name: Agryco
nav: Providers
network: true
overview: 'Agryco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, E-Commerce, Marketplace, and Farm Supplies.


  Agryco''s developer surface includes engineering blog, support, YouTube channel, and 8 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.68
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
    developer_ergonomics: 3.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agriconomie/agriconomie-2026-08-07T161046.png
security:
- kind: domain-security
  name: Agryco Domain Security
  slug: agriconomie-domain-security
  summary_line: TLSv1.3
slug: agriconomie
tags:
- Agriculture
- AgTech
- E-Commerce
- Marketplace
- Farm Supplies
- Agricultural Inputs
- Retail
- France
- Europe
- Company
website: https://www.agryco.com/
---
