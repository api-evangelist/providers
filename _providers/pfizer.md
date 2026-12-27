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
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pfizer.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/pfizer/security/pfizer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pfizer-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pfizer-opensource
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pfizer
- group: company
  title: ''
  type: Website
  url: https://www.pfizer.com
- group: build
  title: ''
  type: Integrations
  url: https://www.pfizer.com/about/partners/research-and-business-development-partnerships
description: Pfizer is a Fortune 500 American multinational pharmaceutical and biotechnology corporation that researches, develops, and manufactures medicines and vaccines for a wide range of medical disciplines.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pfizer.png
layout: provider
modified: '2026-10-06'
name: Pfizer
nav: Providers
network: true
overview: Pfizer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 100.
press:
- date: ''
  title: XtalPi and Pfizer Expand Strategic Collaboration to ...
  url: https://www.prnewswire.com/news-releases/xtalpi-and-pfizer-expand-strategic-collaboration-to-advance-ai-driven-drug-discovery-and-materials-science-simulations-302494033.html
- date: ''
  title: 'Artificial Intelligence: On a mission to Make Clinical Drug ...'
  url: https://www.pfizer.com/news/articles/artificial_intelligence_on_a_mission_to_make_clinical_drug_development_faster_and_smarter
- date: ''
  title: Driving Patient-Centric Innovation in Life Sciences Using ...
  url: https://aws.amazon.com/solutions/case-studies/pfizer-PACT-case-study/
- date: ''
  title: A New Consumer Digital Product Providing Answers You ...
  url: https://www.pfizer.com/news/articles/introducing_health_answers_pfizer_new_consumer_digital_product_providing_answers
- date: ''
  title: 'Accelerating Innovation: Pfizer''s 2025 AI Festival'
  url: https://www.pfizer.com/news/articles/accelerating_innovation_pfizers_2025_ai_festival
random_paper: 16
score:
  band: minimal
  composite: 1.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 1.2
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
security:
- kind: domain-security
  name: Pfizer Domain Security
  slug: pfizer-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pfizer
tags:
- Fortune 100
website: https://www.pfizer.com
---
