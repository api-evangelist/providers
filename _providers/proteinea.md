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
  href: https://artifacts.apis.io/proteinea/security/proteinea-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proteinea-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proteinea.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proteinea
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proteinea.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.proteinea.com/contact-us
- group: build
  href: https://artifacts.apis.io/proteinea/packages/proteinea-packages.yml
  title: ''
  type: Packages
  url: packages/proteinea-packages.yml
created: '2026-07-17'
description: Proteinea is an AI-driven biotechnology company engineering next-generation therapeutic antibodies. It integrates protein language models, computational biology and biological automation to design, optimize and validate biologics faster and more safely. Proteinea is the creator of Ankh, an optimized general-purpose protein language model, and operates a Protein Engineering Platform (PEP) for multi-parameter optimization and RaGene for AI-driven codon/gene optimization, with a focus on rational Fc-domain engineering for context-specific immune tuning, enhanced half-life and targeted biodistribution. Headquartered in Cairo, Egypt with offices in Cambridge/ Boston, MA and a presence at KAUST, Saudi Arabia. Backed by 500 Global, IndieBio/SOSV, Shorooq Partners, Sawari Ventures and others. The company exposes research software (open-source models and benchmarks) rather than a public developer API.
image: https://github.com/proteinea.png
layout: provider
modified: '2026-07-20'
name: Proteinea
nav: Providers
network: true
overview: 'Proteinea is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Artificial Intelligence, Machine Learning, and Protein Engineering.


  Proteinea''s developer surface includes support and 5 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proteinea/proteinea-2026-09-02T152224.png
security:
- kind: domain-security
  name: Proteinea Domain Security
  slug: proteinea-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: proteinea
tags:
- Company
- Biotechnology
- Artificial Intelligence
- Machine Learning
- Protein Engineering
- Drug Discovery
- Antibodies
- Computational Biology
- Open Source
- Life Sciences
website: https://proteinea.com
---
