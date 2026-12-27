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
  href: https://artifacts.apis.io/bighat-biosciences/security/bighat-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bighat-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bighatbio.com
- group: company
  title: ''
  type: Blog
  url: https://www.bighatbio.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BigHat-Biosciences
created: '2026-07-17'
description: BigHat Biosciences is a biotechnology company that pairs machine learning with a high-throughput, fully integrated wet lab to design next-generation antibody-based therapeutics. Its platform closes the loop between in-silico antibody design and in-house synthesis and characterization, generating proprietary experimental data that trains its models and speeds the discovery of biologics with improved developability. The company has publicly discussed its Reccy antibody design studio (RADS) and has entered machine-learning-enabled biologics collaborations with Eli Lilly (including Lilly TuneLab), Johnson & Johnson, and Lonza/Synaffix. BigHat is a private, venture-backed company (8VC, a16z) and maintains a public GitHub organization of open-source computational-biology tooling. It does not currently publish a public developer API.
image: https://cdn.prod.website-files.com/64ff35ef45fc1e4545e5ffa1/64ff35ef45fc1e4545e6019f_bighat-webclip.png
layout: provider
modified: '2026-07-18'
name: BigHat Biosciences
nav: Providers
network: true
overview: 'BigHat Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Antibody Design, Machine Learning, and Drug Discovery.


  BigHat Biosciences'' developer surface includes engineering blog and 3 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 12.1
      score: 2.5
      weight: 0.15
    base: 5.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.46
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
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/bighat-biosciences/bighat-biosciences-2026-07-25T202932.png
security:
- kind: domain-security
  name: BigHat Biosciences Domain Security
  slug: bighat-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bighat-biosciences
tags:
- Company
- Biotechnology
- Antibody Design
- Machine Learning
- Drug Discovery
- Therapeutics
- Artificial Intelligence
- Life Sciences
website: https://bighatbio.com
---
