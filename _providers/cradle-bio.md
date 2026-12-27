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
api_count: 1
apis:
- description: The Cradle Platform API is an enterprise REST API for programmatic access to Cradle's AI-driven protein engineering platform. It is organized under per-workspace v2 endpoints and exposes resource grou
  name: Cradle Platform API
  slug: cradle-platform-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/cradle-bio/security/cradle-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cradle-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cradle.bio
- group: other
  title: ''
  type: Platform
  url: https://www.cradle.bio/platform
- group: other
  title: ''
  type: Application
  url: https://app.cradle.bio
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cradle.bio
- group: docs
  title: ''
  type: APIReference
  url: https://docs.cradle.bio/api/
- group: build
  title: ''
  type: SDKs
  url: https://docs.cradle.bio/sdk/cradle/sdk/
- group: company
  title: ''
  type: Blog
  url: https://www.cradle.bio/blog
- group: company
  title: ''
  type: Careers
  url: https://www.cradle.bio/careers
- group: auth
  title: ''
  type: Security
  url: https://www.cradle.bio/security
- group: build
  title: ''
  type: PyPIPackage
  url: https://pypi.org/project/cradle-sdk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cradlebio
- group: other
  title: ''
  type: BoltzModel
  url: https://github.com/cradlebio/boltz
- group: other
  title: ''
  type: CustomPredictorTemplate
  url: https://github.com/cradlebio/custom-predictor-template
- group: other
  title: ''
  type: Bioutils
  url: https://github.com/cradlebio/bioutils
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cradlebio
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/cradlebio
- group: other
  title: ''
  type: GoogleCloudCaseStudy
  url: https://cloud.google.com/customers/cradlebio
- group: company
  title: ''
  type: BayerPartnership
  url: https://www.bayer.com/en/us/news-stories/ai-enabled-antibody-discovery-and-optimization
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Cradle_(company)
created: '2026-05-25'
description: Cradle is a Dutch–Swiss biotechnology software company founded in 2021 with headquarters in Amsterdam and an office in Zurich, building an AI-powered protein engineering platform for industrial biotech and biopharma R&D teams. The platform combines proprietary generative AI models — trained on billions of natural protein sequences and on data produced in Cradle's own Amsterdam wet lab — with a web application and REST API/Python SDK so that scientists can design, simulate, and co-optimize amino-acid sequence variants across multiple measurable properties such as activity, binding affinity, stability, expression, and developability. Core platform capabilities include AI candidate generation, multi-property co-optimization, virtual plate design, experimental data management with full versioning and audit trails, task orchestration (analyze data, diversify, engineer, select, search, train) across modalities including antibodies/mAbs, enzymes, vaccines, therapeutic peptides, and
  food ingredients, plus a Custom Predictors framework letting customers plug in their own ML models. Cradle is sold as enterprise SaaS to R&D organizations — disclosed customers and partners include Johnson & Johnson Janssen, Bayer, Novozymes/Novonesis, and Twist Bioscience, with the platform serving six of the top 25 global pharma companies and over 50 active R&D programs. The company has raised approximately $115M to date across a seed round (Index Ventures, 2022), a $24M Series A (Index Ventures, 2023), and a $73M Series B (IVP, 2024). Co-founders are Stef van Grieken (CEO), Jelle Prins, Elise de Reus, Eli Bixby, and Harmen van Rossum.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cradle-bio.png
layout: provider
modified: '2026-05-25'
name: Cradle
nav: Providers
network: true
overview: 'Cradle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Protein Engineering, Generative Biology, Generative AI, Foundation Models, and Machine Learning.


  Cradle''s developer surface includes documentation, API reference, engineering blog, and 17 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 12.1
      score: 6.8
      weight: 0.15
    base: 12.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cradle-bio/cradle-bio-2026-06-20T175201.png
security:
- kind: domain-security
  name: Cradle Domain Security
  slug: cradle-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cradle-bio
tags:
- Protein Engineering
- Generative Biology
- Generative AI
- Foundation Models
- Machine Learning
- Biotechnology
- Biopharma
- Drug Discovery
- Antibody Discovery
- Enzyme Engineering
- Vaccines
- Therapeutic Peptides
- Industrial Biotech
- Synthetic Biology
- Computational Biology
- Wet Lab
- Life Sciences
- Custom Predictors
website: https://www.cradle.bio
---
