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
  href: https://artifacts.apis.io/retro-biosciences/security/retro-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/retro-biosciences-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/retro-biosciences/llms/retro-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/retro-biosciences-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.retro.bio/
- group: company
  title: ''
  type: About
  url: https://www.retro.bio/science
- group: other
  title: ''
  type: Product
  url: https://www.retro.bio/pipeline
- group: other
  title: ''
  type: Team
  url: https://www.retro.bio/team
- group: company
  title: ''
  type: Blog
  url: https://www.retro.bio/blog
- group: company
  title: ''
  type: Careers
  url: https://www.retro.bio/careers
- group: operate
  title: ''
  type: Contact
  url: mailto:hi@retro.bio
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/retrobiosciences
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/retro-biosciences
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RetroBio_
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/retro-biosciences-stock
coverage:
  checked: '2026-08-05'
  detail: Retro Biosciences is a preclinical therapeutics developer whose products are drugs, not software; its entire published site is the seven URLs in its own sitemap.xml (home, science, pipeline, team, careers, blog, one post), and api., developer. and docs.retro.bio are Vercel wildcard records that answer DEPLOYMENT_NOT_FOUND rather than serving anything.
  evidence:
  - status: 200
    url: https://www.retro.bio/sitemap.xml
  - status: 404
    url: https://www.retro.bio/openapi.json
  - status: 404
    url: https://www.retro.bio/.well-known/agent-card.json
  - status: 404
    url: https://www.retro.bio/.well-known/security.txt
  - status: 404
    url: https://api.retro.bio/openapi.json
  - status: 404
    url: https://developer.retro.bio/
  - status: 404
    url: https://docs.retro.bio/
  - status: 404
    url: https://www.retro.bio/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Retro Biosciences is a Redwood City, California longevity biotechnology company founded in 2021 whose stated mission is to add ten years to healthy human lifespan. Its published preclinical pipeline spans RTR242, a small-molecule autophagy-flux booster aimed at Alzheimer''s disease; RTR888, iPSC-derived microglial progenitors for CNS conditions; RTR890, iPSC-derived hematopoietic stem cells for blood disorders; AAV-delivered in vivo tissue reprogramming for osteoarthritis and age-related hearing loss; and AI-designed protein therapeutics, the last built on a 2025 collaboration with OpenAI on a protein-engineering model for reprogramming factors. Retro was seeded with $180M from Sam Altman and reported a $1.8B valuation in 2026. It is a therapeutics company rather than a software company: it operates a public GitHub organization of internal lab-automation and bioinformatics tooling, but publishes no API, SDK, developer portal or machine-readable contract of any kind.'
image: https://www.retro.bio/opengraph-image.jpg
layout: provider
modified: '2026-08-05'
name: Retro Biosciences
nav: Providers
network: true
overview: 'Retro Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Life Sciences, Longevity, and Aging.


  Retro Biosciences'' developer surface includes engineering blog and 12 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.21
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/retro-biosciences/retro-biosciences-2026-09-02T153636.png
security:
- kind: domain-security
  name: Retro Biosciences Domain Security
  slug: retro-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS
slug: retro-biosciences
tags:
- Company
- Biotechnology
- Life Sciences
- Longevity
- Aging
- Therapeutics
- Cell Therapy
- Gene Therapy
- Drug Discovery
- Regenerative Medicine
- Neuroscience
- United States
website: https://www.retro.bio/
---
