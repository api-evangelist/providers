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
  href: https://artifacts.apis.io/immunai/security/immunai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/immunai-domain-security.yml
- group: design
  href: https://artifacts.apis.io/immunai/conformance/immunai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/immunai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/immunai/llms/immunai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/immunai-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.immunai.com/
- group: company
  title: ''
  type: About
  url: https://www.immunai.com/company/
- group: other
  title: ''
  type: Product
  url: https://www.immunai.com/platform/
- group: other
  title: ''
  type: Solutions
  url: https://www.immunai.com/solutions/
- group: company
  title: ''
  type: Partners
  url: https://www.immunai.com/collaboration/
- group: company
  title: ''
  type: Careers
  url: https://www.immunai.com/careers/
- group: operate
  title: ''
  type: Contact
  url: https://www.immunai.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.immunai.com/resources/
- group: company
  title: ''
  type: BlogFeeds
  url: https://www.immunai.com/feed/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.immunai.com/category/press-releases/
- group: other
  title: ''
  type: Research
  url: https://www.immunai.com/category/publications/
- group: other
  title: ''
  type: Podcasts
  url: https://www.immunai.com/category/podcasts/
- group: learn
  title: ''
  type: Videos
  url: https://www.immunai.com/category/video/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.immunai.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/immunai/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Immunaitech
- group: learn
  title: ''
  type: Youtube
  url: https://www.youtube.com/channel/UC4RFLZLSaNvIkbgyJY2hncw
- group: other
  href: https://artifacts.apis.io/immunai/privacy/immunai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/immunai-privacy-policy.yml
created: '2026-08-04'
description: Immunai is a New York-headquartered biotechnology company, founded in December 2018, that maps the human immune system at single-cell resolution and applies machine learning to drug discovery and development. Its central asset is AMICA (Annotated Multiomic Immune Cell Atlas), a cell-level immune knowledge base built from single-cell multiomics — RNA transcriptome, surface proteome, TCR/BCR repertoire and spatial transcriptomics — harmonized across thousands of public and proprietary studies covering hundreds of diseases and immune cell types, paired with an ImmunoDynamics Engine used for target discovery, preclinical evaluation and clinical trial optimization. Immunai works through partnerships with biopharmaceutical companies and research institutions rather than a self-serve product, and as of this profile it publishes no public developer portal, API documentation, machine-readable specification or SDKs. Offices are in New York, Tel Aviv, Prague and Zurich; the company acquired
  Dropprint Genomics (2021) and Nebion (2021).
image: https://www.immunai.com/wp-content/uploads/2022/06/Social.png
layout: provider
modified: '2026-08-04'
name: Immunai
nav: Providers
network: true
overview: 'Immunai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunology, Drug Discovery, and Artificial Intelligence.


  Immunai''s developer surface includes engineering blog, YouTube channel, and 19 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 12.1
      score: 8.9
      weight: 0.15
    base: 8.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.25
  coverage:
    artifact_dirs: 9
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
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/immunai/immunai-2026-08-07T170627.png
security:
- kind: domain-security
  name: Immunai Domain Security
  slug: immunai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: immunai
tags:
- Company
- Biotechnology
- Immunology
- Drug Discovery
- Artificial Intelligence
- Machine Learning
- Single-Cell Genomics
- Multiomics
- Clinical Trials
- Life Sciences
website: https://www.immunai.com/
---
