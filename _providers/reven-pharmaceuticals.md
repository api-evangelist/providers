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
  href: https://artifacts.apis.io/reven-pharmaceuticals/security/reven-pharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reven-pharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://reven.com/
- group: company
  title: ''
  type: Blog
  url: https://reven.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://reven.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://reven.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/revenpharmaceuticals
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/reven-pharmaceuticals_stock/
- group: agent
  href: https://artifacts.apis.io/reven-pharmaceuticals/llms/reven-pharmaceuticals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/reven-pharmaceuticals-llms.txt
coverage:
  checked: '2026-08-26'
  detail: Reven is a 15-person clinical-stage drug developer whose product is an IV pharmaceutical (RJX), not software - reven.com is a WordPress corporate/investor site where every contract-discovery path 404s and the only machine-readable endpoint is the CMS's own default /wp-json/ (228 WordPress core and plugin routes, no Reven product).
  evidence:
  - status: 404
    url: https://reven.com/openapi.json
  - status: 404
    url: https://reven.com/graphql
  - status: 404
    url: https://reven.com/.well-known/agent-card.json
  - status: 404
    url: https://reven.com/llms.txt
  - status: 200
    url: https://reven.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: Reven Pharmaceuticals is a privately held, clinical-stage biopharmaceutical company founded in 1999 and headquartered in Broomfield, Colorado. Reven develops medicines from its proprietary RJX Technology platform - a patented, first-in-class intravenous composition of anti-oxidant and anti-inflammatory ingredients - and is advancing candidates for sepsis, multi-system inflammation, cytokine release syndrome, ARDS and vascular, oncology, CNS and ocular indications. Its lead candidate, Rejuveinix (RJX), completed a double-blind, placebo-controlled Phase 1 dose-escalation study in healthy volunteers and received FDA clearance of an Investigational New Drug application for the treatment of COVID-19. Reven publishes a corporate and investor website at reven.com covering its pipeline, modalities, clinical trials, expanded-access program and news, but operates no public developer program, API, SDK or machine-readable interface of any kind.
image: https://reven.com/wp-content/uploads/2021/12/Reven_Logo_Header-1.png
layout: provider
modified: '2026-08-26'
name: Reven Pharmaceuticals
nav: Providers
network: true
overview: 'Reven Pharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, Biotechnology, Life Sciences, and Clinical Trials.


  Reven Pharmaceuticals'' developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/reven-pharmaceuticals/reven-pharmaceuticals-2026-09-02T153703.png
security:
- kind: domain-security
  name: Reven Pharmaceuticals Domain Security
  slug: reven-pharmaceuticals-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reven-pharmaceuticals
tags:
- Company
- Pharmaceuticals
- Biotechnology
- Life Sciences
- Clinical Trials
- Drug Development
- Health
website: https://reven.com/
---
