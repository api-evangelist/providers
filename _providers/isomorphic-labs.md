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
  href: https://artifacts.apis.io/isomorphic-labs/security/isomorphic-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isomorphic-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.isomorphiclabs.com
- group: other
  title: ''
  type: OurTech
  url: https://www.isomorphiclabs.com/our-tech
- group: company
  title: ''
  type: Partnerships
  url: https://www.isomorphiclabs.com/partnerships
- group: other
  title: ''
  type: OurTeam
  url: https://www.isomorphiclabs.com/our-team
- group: other
  title: ''
  type: LifeAtIso
  url: https://www.isomorphiclabs.com/life-at-iso
- group: company
  title: ''
  type: Careers
  url: https://www.isomorphiclabs.com/work-with-us
- group: other
  title: ''
  type: JobOpenings
  url: https://www.isomorphiclabs.com/job-openings
- group: company
  title: ''
  type: Newsroom
  url: https://www.isomorphiclabs.com/news
- group: other
  title: ''
  type: AlphaFoldServer
  url: https://alphafoldserver.com
- group: build
  title: ''
  type: AlphaFold3Code
  url: https://github.com/google-deepmind/alphafold3
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/isomorphiclabs
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/IsomorphicLabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/isomorphic-labs
- group: operate
  title: ''
  type: PressContact
  url: mailto:press@isomorphiclabs.com
- group: operate
  title: ''
  type: PartneringContact
  url: mailto:partnering@isomorphiclabs.com
- group: operate
  title: ''
  type: GeneralContact
  url: mailto:connecting@isomorphiclabs.com
- group: company
  title: ''
  type: Blog
  url: https://www.isomorphiclabs.com/news
created: '2026-05-24'
description: Isomorphic Labs is a London-based AI-first drug discovery company spun out of Google DeepMind in 2021 and operating as an Alphabet subsidiary. Founded and led by Sir Demis Hassabis, the company applies frontier AI — including derivatives of the Nobel-winning AlphaFold system and its proprietary Unified Drug Design Engine — to accelerate the design of small-molecule and biologic therapeutics across oncology, immunology, and other therapeutic areas. The Drug Design Engine is positioned as a target- and disease-agnostic, multi-modality platform that combines predictive and generative models with a curated proprietary life-science "Dataverse" and large-scale GPU infrastructure. Isomorphic Labs monetises through strategic pharmaceutical research collaborations — disclosed deals include Novartis (January 2024, expanded February 2025), Eli Lilly, and Johnson & Johnson (January 2026) — and through its own internal therapeutic pipeline. The company closed a $600M external Series B investment
  round in March 2025. Isomorphic Labs does not operate a public developer API, SDK, or open-source release of its Drug Design Engine; external researcher access to AlphaFold-family models is provided separately by Google DeepMind via the free AlphaFold Server (alphafoldserver.com) for non-commercial use, and via the open-source AlphaFold 3 inference code released by DeepMind. The Isomorphic Labs GitHub organisation hosts only a small number of forks of internal Kubernetes and configuration-management tooling.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/isomorphic-labs.png
layout: provider
modified: '2026-05-24'
name: Isomorphic Labs
nav: Providers
network: true
overview: 'Isomorphic Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Drug Discovery, Pharmaceuticals, Life Sciences, and Biotechnology.


  Isomorphic Labs'' developer surface includes engineering blog and 17 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 6.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.64
  coverage:
    artifact_dirs: 4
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
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 4.6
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
screenshot: https://apis.io/screenshots/isomorphic-labs/isomorphic-labs-2026-06-20T183621.png
security:
- kind: domain-security
  name: Isomorphic Labs Domain Security
  slug: isomorphic-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: isomorphic-labs
tags:
- Artificial Intelligence
- Drug Discovery
- Pharmaceuticals
- Life Sciences
- Biotechnology
- Computational Biology
- Protein Structure
- Alpha Fold
- Generative AI
- Foundation Models
- Small Molecule
- Biologics
- Oncology
- Immunology
- Alphabet
- DeepMind
website: https://www.isomorphiclabs.com
---
