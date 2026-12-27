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
  href: https://artifacts.apis.io/kuehnle-agrosystems/security/kuehnle-agrosystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kuehnle-agrosystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kuehnleagro.com/
- group: other
  title: ''
  type: Technology
  url: https://www.kuehnleagro.com/technology
- group: other
  title: ''
  type: Product
  url: https://www.kuehnleagro.com/astaxanthin
- group: other
  title: ''
  type: Product
  url: https://www.kuehnleagro.com/protein
- group: other
  title: ''
  type: Process
  url: https://www.kuehnleagro.com/dark-fermentation
- group: operate
  title: ''
  type: Contact
  url: https://www.kuehnleagro.com/contact
- group: operate
  title: ''
  type: Support
  url: https://www.kuehnleagro.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kuehnle-agrosystems-inc.
- group: company
  title: ''
  type: Partners
  url: https://www.corbion.com/media/press-release/3135449?language=English
- group: agent
  href: https://artifacts.apis.io/kuehnle-agrosystems/llms/kuehnle-agrosystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kuehnle-agrosystems-llms.txt
coverage:
  checked: '2026-08-23'
  detail: Kuehnle AgroSystems sells microalgae-derived ingredients — natural astaxanthin and algal protein produced by a patented dark-fermentation process — so software is not the product; kuehnleagro.com is a six-page Squarespace marketing site whose sitemap lists six URLs and no developer, docs or API page, there is no GitHub organization or npm/PyPI package under the company name, and api./docs./developer..kuehnleagro.com are wildcard DNS to a Squarespace address whose TLS certificate does not cover them, so no HTTPS connection to them is possible.
  evidence:
  - status: 404
    url: https://www.kuehnleagro.com/openapi.json
  - status: 404
    url: https://www.kuehnleagro.com/api-docs
  - status: 404
    url: https://www.kuehnleagro.com/developers
  - status: 404
    url: https://www.kuehnleagro.com/llms.txt
  - status: 404
    url: https://www.kuehnleagro.com/.well-known/agent-card.json
  - status: 404
    url: https://www.kuehnleagro.com/.well-known/security.txt
  - status: 0
    url: https://api.kuehnleagro.com/
  - status: 404
    url: https://api.github.com/orgs/kuehnleagro
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Kuehnle AgroSystems, Inc. (KAS) is a Honolulu, Hawaii microalgae biotechnology company founded in 2007 by Dr. Adelheid "Heidi" Kuehnle, with a second site in Cork, Ireland. KAS produces high-value natural products from microalgae for the food, feed and health markets using a patented heterotrophic "dark fermentation" process and proprietary non-GMO Hawaiian algal strains that run in standard fermentation equipment rather than open ponds or photobioreactors, compressing production from weeks to days with substantially lower cost, land, water and energy use. Its lead products are natural astaxanthin and algal protein, sold into nutraceuticals, cosmetics and skincare, functional foods and beverages, and aquaculture and animal feed; in August 2025 KAS entered a development and commercialization partnership with Corbion for an esterified natural astaxanthin. KAS sells ingredients, strains and fermentation process technology rather than software: it publishes no API, developer program,
  SDK, or machine-readable contract, and kuehnleagro.com is a six-page Squarespace marketing site.'
image: https://static1.squarespace.com/static/641fd5cedcca7622021a7b58/t/6622e938ae3f8f1f752d2240/1713563960811/KAS%2Blogo_white_gray-3.png?format=1500w
layout: provider
modified: '2026-08-23'
name: Kuehnle AgroSystems
nav: Providers
network: true
overview: 'Kuehnle AgroSystems is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Microalgae, Fermentation, and Astaxanthin.


  Kuehnle AgroSystems'' developer surface includes support and 10 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.83
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kuehnle-agrosystems/kuehnle-agrosystems-2026-09-02T150157.png
security:
- kind: domain-security
  name: Kuehnle AgroSystems Domain Security
  slug: kuehnle-agrosystems-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kuehnle-agrosystems
tags:
- Company
- Biotechnology
- Microalgae
- Fermentation
- Astaxanthin
- Ingredients
- Food and Beverage
- Aquaculture
- Nutraceuticals
- AgTech
- Hawaii
website: https://www.kuehnleagro.com/
---
