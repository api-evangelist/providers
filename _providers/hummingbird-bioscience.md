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
  href: https://artifacts.apis.io/hummingbird-bioscience/security/hummingbird-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hummingbird-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hummingbirdbioscience.com/
- group: company
  title: ''
  type: About
  url: https://hummingbirdbioscience.com/about-us/
- group: other
  title: ''
  type: Science
  url: https://hummingbirdbioscience.com/science/
- group: other
  title: ''
  type: Pipeline
  url: https://hummingbirdbioscience.com/pipeline/
- group: other
  title: ''
  type: Publications
  url: https://hummingbirdbioscience.com/publications/
- group: company
  title: ''
  type: News
  url: https://hummingbirdbioscience.com/news/
- group: company
  title: ''
  type: Partnering
  url: https://hummingbirdbioscience.com/partnering/
- group: operate
  title: ''
  type: Contact
  url: https://hummingbirdbioscience.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://hummingbirdbioscience.com/careers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hummingbirdbioscience.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hummingbirdbio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hummingbird-bioscience
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hummingbirdbio
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCmPba8fq01BA7ArZPo51HGg
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://forgeglobal.com/hummingbird-bioscience_stock/
- group: build
  href: https://artifacts.apis.io/hummingbird-bioscience/packages/hummingbird-bioscience-packages.yml
  title: ''
  type: Packages
  url: packages/hummingbird-bioscience-packages.yml
- group: agent
  href: https://artifacts.apis.io/hummingbird-bioscience/llms/hummingbird-bioscience-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hummingbird-bioscience-llms.txt
- group: other
  href: https://artifacts.apis.io/hummingbird-bioscience/privacy/hummingbird-bioscience-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hummingbird-bioscience-privacy-policy.yml
coverage:
  checked: '2026-08-22'
  detail: Hummingbird Bioscience is a clinical-stage biotherapeutics developer whose products are antibodies and ADCs licensed to pharma partners — its WordPress corporate site has no developer, docs or API section anywhere in its navigation, its own GitHub organization (github.com/hummingbirdbio) has zero public repositories, and no api./docs./developer. subdomain resolves.
  evidence:
  - status: 202
    url: https://hummingbirdbioscience.com/
  - status: 200
    url: https://web.archive.org/web/20260107084440id_/https://hummingbirdbioscience.com/
  - status: 200
    url: https://api.github.com/orgs/hummingbirdbio/repos
  - status: 202
    url: https://hummingbirdbioscience.com/.well-known/agent-card.json
  - status: 404
    url: https://pypi.org/pypi/hummingbird-bioscience/json
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Hummingbird Bioscience is a clinical-stage precision biotherapeutics company headquartered at The Galen, Singapore Science Park, with US operations, discovering and developing antibody-based medicines — including next-generation antibody-drug conjugates (ADCs) — for hard-to-treat cancers and autoimmune disease. Its Rational Antibody Discovery (RAD) platform pairs computational target and epitope modelling with proprietary immunization strategies and Abvantage mice, and is combined with in-house linker-payload chemistry to engineer epitope-specific, high-affinity antibodies. Clinical programs include HMBD-001 (anti-HER3 monoclonal antibody) and HMBD-501 (HER3-targeted ADC, first patient dosed January 2026); HMBD-002 (anti-VISTA) was licensed to Percheron Therapeutics in 2025 and further antibodies were licensed to Immunome. The company sells drug programs and partnerships, not software: it publishes no developer program, API, SDK or machine-readable contract.'
image: https://hummingbirdbioscience.com/wp-content/uploads/2022/12/social-share.png
layout: provider
modified: '2026-08-22'
name: Hummingbird Bioscience
nav: Providers
network: true
overview: 'Hummingbird Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Drug Discovery.


  Hummingbird Bioscience''s developer surface includes product news, YouTube channel, and 17 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 7.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hummingbird-bioscience/hummingbird-bioscience-2026-09-02T145755.png
security:
- kind: domain-security
  name: Hummingbird Bioscience Domain Security
  slug: hummingbird-bioscience-domain-security
  summary_line: TLSv1.3
slug: hummingbird-bioscience
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Drug Discovery
- Antibody Therapeutics
- Oncology
- Precision Medicine
- Clinical Trials
- Singapore
website: https://hummingbirdbioscience.com/
---
