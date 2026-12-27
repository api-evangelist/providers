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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.novartis.com/news
- group: auth
  href: https://artifacts.apis.io/novartis/security/novartis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novartis-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novartis
- group: company
  title: ''
  type: Website
  url: https://www.novartis.com/
- group: other
  title: ''
  type: OpenSource
  url: https://www.novartis.com/open-source
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Novartis
created: '2026-05-05'
description: Novartis AG is a Swiss multinational pharmaceutical corporation headquartered in Basel, Switzerland, and one of the largest pharmaceutical companies in the world by revenue. The company focuses on innovative medicines across oncology, immunology, neuroscience, cardiovascular, renal, and metabolic disease areas. Novartis does not publish a public external developer API. The company does maintain an Open Source Science programme that releases scientific computing libraries, Drupal modules, and informatics tooling on GitHub for use by the research community.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novartis.png
layout: provider
modified: '2026-10-06'
name: Novartis
nav: Providers
network: true
overview: 'Novartis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Healthcare, Biotechnology, Life Sciences, and Open Source Science.


  Novartis'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.08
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
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/novartis/novartis-2026-06-20T190433.png
security:
- kind: domain-security
  name: Novartis Domain Security
  slug: novartis-domain-security
  summary_line: TLSv1.3 · DMARC
slug: novartis
tags:
- Pharmaceuticals
- Healthcare
- Biotechnology
- Life Sciences
- Open Source Science
website: https://www.novartis.com/
---
