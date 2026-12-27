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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/iambic/security/iambic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iambic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iambic.ai/
- group: other
  title: ''
  type: Pipeline
  url: https://www.iambic.ai/pipeline
- group: other
  title: ''
  type: Platform
  url: https://www.iambic.ai/platform
- group: company
  title: ''
  type: Newsroom
  url: https://www.iambic.ai/news
- group: other
  title: ''
  type: Publications
  url: https://www.iambic.ai/publications
- group: company
  title: ''
  type: Careers
  url: https://www.iambic.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.iambic.ai/contact
- group: other
  title: ''
  type: Email
  url: mailto:contact@iambic.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/iambictherapeutics
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/iambictx
- group: company
  title: ''
  type: Blog
  url: https://www.iambic.ai/news
- group: other
  title: ''
  type: Pipeline
  url: ''
- group: company
  title: ''
  type: Partnerships
  url: ''
- group: other
  title: ''
  type: Recognition
  url: ''
- group: auth
  title: ''
  type: Authentication
  url: ''
- group: auth
  title: ''
  type: Compliance
  url: ''
- group: other
  title: ''
  type: Facilities
  url: ''
created: '2026-05-23'
description: Iambic Therapeutics is a clinical-stage AI drug discovery company headquartered in San Diego. Its proprietary AI platform pairs the NeuralPLexer 3D generative model for protein-ligand structure prediction with the Enchant multimodal transformer for clinical and preclinical endpoint prediction, integrated with automated wet-lab capabilities. Iambic's clinical pipeline includes IAM1363 (HER2), IAM-K1 (KIF18A), and IAM-C1 (CDK2/4) in oncology. Iambic is a therapeutics developer rather than an API provider and does not publish a public developer API or open-source platform.
features:
- description: 3D generative model that predicts protein-ligand complex structures directly from amino acid sequence and ligand graph inputs, reported in Nature Machine Intelligence with state-of-the-art docking and binding-site performance.
  name: NeuralPLexer
- description: Multimodal transformer that predicts clinical and preclinical endpoints from molecular structures.
  name: Enchant
- description: Closed-loop coupling of AI design with high-throughput automated wet-lab synthesis and assay capabilities.
  name: Automated Wet-Lab Integration
- description: Programs such as IAM1363 designed to cross the blood-brain barrier for CNS and brain-metastatic oncology indications.
  name: Brain-Penetrant Small Molecules
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/iambic.png
layout: provider
modified: '2026-05-23'
name: Iambic Therapeutics
nav: Providers
network: true
overview: 'Iambic Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Drug Discovery, AI for Science, Therapeutics, Biotechnology, and Oncology.


  Iambic Therapeutics'' developer surface includes engineering blog, authentication, and 10 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.04
      facet: regulatory
      mean: 12.1
      score: 11.8
      weight: 0.15
    base: 9.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.04
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iambic/iambic-2026-06-20T183104.png
security:
- kind: domain-security
  name: Iambic Therapeutics Domain Security
  slug: iambic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iambic
tags:
- Drug Discovery
- AI for Science
- Therapeutics
- Biotechnology
- Oncology
- Clinical-Stage Pipeline
- Generative Chemistry
- Structural Biology
use_cases:
- description: End-to-end design of novel small-molecule therapeutics using generative AI.
  name: AI-Driven Small-Molecule Design
- description: Structural prediction to support hit discovery and lead optimization.
  name: Protein-Ligand Structure Prediction
- description: Machine-learning prediction of preclinical and clinical endpoints to guide program selection.
  name: Clinical Endpoint Prediction
website: https://www.iambic.ai/
---
