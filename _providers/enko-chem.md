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
  href: https://artifacts.apis.io/enko-chem/security/enko-chem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enko-chem-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/enko-chem/llms/enko-chem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enko-chem-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.enko.ag/
- group: company
  title: ''
  type: About
  url: https://www.enko.ag/about-enko
- group: other
  title: ''
  type: Platform
  url: https://www.enko.ag/our-platform
- group: company
  title: ''
  type: Blog
  url: https://www.enko.ag/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enko-chem
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enko.ag/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.enko.ag/legal
- group: operate
  title: ''
  type: Contact
  url: https://www.enko.ag/contact
- group: company
  title: ''
  type: Careers
  url: https://www.enko.ag/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enko-ag
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/enko-chem_stock/
- group: other
  href: https://artifacts.apis.io/enko-chem/privacy/enko-chem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enko-chem-privacy-policy.yml
coverage:
  checked: '2026-08-12'
  detail: Enko is a crop-protection chemistry R&D company whose ENKOMPASS platform is internal discovery tooling, not a product — the Webflow marketing site 404s on every spec, docs and .well-known path, no api/docs/developer subdomain resolves, and the github.com/enko-chem org holds only seven forks of third-party scientific tools with no first-party code.
  evidence:
  - status: 404
    url: https://www.enko.ag/openapi.json
  - status: 404
    url: https://www.enko.ag/.well-known/agent-card.json
  - status: 404
    url: https://www.enko.ag/developers
  - status: 404
    url: https://www.enko.ag/llms.txt
  - status: 200
    url: https://api.github.com/orgs/enko-chem/repos
  reason: no-developer-program
  state: none
created: '2026-08-12'
description: Enko Chem, Inc. (Enko) is an agricultural life sciences company founded in 2017 and headquartered in Mystic, Connecticut, where it operates an 89,000 sq ft research lab and greenhouse campus. Enko discovers and develops next-generation crop protection chemistry — weed, disease, insect and soil-pest control — using its proprietary ENKOMPASS platform, which combines DNA-encoded library screening, structure-based design, artificial intelligence and machine learning to identify new modes of action and lead molecules faster and at lower cost than conventional agrochemical R&D. Enko works through partnerships with Syngenta, Bayer, Nufarm and the Gates Foundation Strategic Investment Fund rather than selling software, and publishes no public API, developer portal, SDK or machine-readable specification.
image: https://cdn.prod.website-files.com/62956a153328518931d92e9b/629ec5af86f484f75e7538b7_Enko%20Logo%20Dark.svg
layout: provider
modified: '2026-08-12'
name: Enko Chem
nav: Providers
network: true
overview: 'Enko Chem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Crop Protection, and Agrochemicals.


  Enko Chem''s developer surface includes engineering blog, legal docs, and 12 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 9.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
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
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enko-chem/enko-chem-2026-09-02T145403.png
security:
- kind: domain-security
  name: Enko Chem Domain Security
  slug: enko-chem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enko-chem
tags:
- Company
- Agriculture
- AgTech
- Crop Protection
- Agrochemicals
- Life Sciences
- Chemistry
- Artificial Intelligence
- Machine Learning
- Drug Discovery
- Research and Development
website: https://www.enko.ag/
---
