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
  href: https://artifacts.apis.io/mendel-ai/security/mendel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mendel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mendel.ai
- group: other
  title: ''
  type: Hypercube
  url: https://www.mendel.ai/hypercube
- group: other
  title: ''
  type: HypercubeCohort
  url: https://www.mendel.ai/product/hypercube-cohort
- group: other
  title: ''
  type: HypercubeAnalyst
  url: https://www.mendel.ai/product/hypercube-analyst
- group: other
  title: ''
  type: BuildYourOwnHypercube
  url: https://www.mendel.ai/product/build-your-own
- group: other
  title: ''
  type: HypercubeApp
  url: https://ai03-hypercube.mendel.ai/
- group: other
  title: ''
  type: AWSMarketplace
  url: https://aws.amazon.com/marketplace/pp/prodview-6fjtfvuwwuhfm
- group: other
  title: ''
  type: AzureMarketplace
  url: https://www.mendel.ai/post/hypercube-platform-from-mendel-now-available-in-the-microsoft-azure-marketplace
- group: other
  title: ''
  type: Publications
  url: https://www.mendel.ai/resources/publications
- group: company
  title: ''
  type: Blog
  url: https://www.mendel.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mendel-ai
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mendel-ai
created: '2026-05-25'
description: Mendel AI is a San Jose, California clinical AI company founded in 2017 by Dr. Karim Galil to streamline oncology research by organizing real-world data and accelerating clinical-trial workflows. Its flagship platform, Mendel Hypercube, pairs large language models with a clinician-built clinical knowledge hypergraph to add physician-like reasoning to LLMs operating over electronic health records, pathology reports, genomic data, clinician notes, claims, diagnostic data, and EDC submissions. Hypercube is offered as three productized experiences — Hypercube Cohort for patient cohort discovery (with funnel-style criteria analysis and direct integration to clinicaltrials.gov), Hypercube Analyst for AI-driven analysis of structured and unstructured real-world data, and Build Your Own Hypercube for custom clinical-data queries. The platform integrates with enterprise data warehouses (Databricks, Snowflake) and BI tools (Tableau, Qlik), and is available through the AWS Marketplace,
  Microsoft Azure Marketplace, and natively on the Snowflake AI Data Cloud. Mendel serves pharma, providers, payers, and research organizations including Quest Diagnostics, Boston Scientific, Gatehouse Bio, and the University of Pennsylvania, with published evidence in oncology trial prescreening. Mendel has no public developer portal, OpenAPI specification, SDK, or open-source GitHub repositories; integration is delivered through enterprise contracts and cloud-marketplace deployments.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mendel-ai.png
layout: provider
modified: '2026-05-25'
name: Mendel AI
nav: Providers
network: true
overview: 'Mendel AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Clinical AI, Healthcare AI, Oncology, Clinical Trials, and Patient Cohort Discovery.


  Mendel AI''s developer surface includes engineering blog, GitHub presence, and 11 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 12.1
      score: 1.4
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.08
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 1.2
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mendel AI Domain Security
  slug: mendel-ai-domain-security
  summary_line: DNSSEC · DMARC
slug: mendel-ai
tags:
- Clinical AI
- Healthcare AI
- Oncology
- Clinical Trials
- Patient Cohort Discovery
- Real-World Data
- Electronic Health Records
- Natural Language Processing
- LLM
- Clinical Knowledge Graph
- Pharmacovigilance
- Precision Medicine
- Life Sciences
website: https://www.mendel.ai
---
