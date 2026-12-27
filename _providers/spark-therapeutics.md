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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/spark-therapeutics/security/spark-therapeutics-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spark-therapeutics-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spark-therapeutics/security/spark-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spark-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gene.com/spark
- group: other
  title: ''
  type: ProductInformation
  url: https://luxturna.com
- group: start
  title: ''
  type: PatientPortal
  url: https://mysparkgeneration.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.roche.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.gene.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spark-therapeutics
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Spark_Therapeutics
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/spark-therapeutics/refs/heads/main/vocabulary/spark-therapeutics-vocabulary.yml
description: Spark Therapeutics is a Philadelphia-based gene therapy company founded in 2013 with roots at Children's Hospital of Philadelphia (CHOP). Spark developed Luxturna (voretigene neparvovec-rzyl), the first FDA-approved gene therapy for a genetic disease in the United States, approved in December 2017 for the treatment of inherited retinal disease caused by biallelic RPE65 mutations. Roche acquired Spark Therapeutics in December 2019 for approximately $4.3 billion, and Spark has since been integrated into the Roche Group, operating as a Genentech subsidiary. The original sparktx.com domain now redirects to gene.com/spark. Spark does not publish any public developer APIs, OpenAPI specifications, SDKs, or GitHub organization. As a pharmaceutical/biotech operating under Roche, Spark's public technical surface is limited to patient and prescriber information for Luxturna and adverse event reporting channels (FDA MedWatch and 1-855-SPARKTX).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spark-therapeutics.png
layout: provider
modified: '2026-05-23'
name: Spark Therapeutics
nav: Providers
network: true
overview: Spark Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Gene Therapy, Rare Disease, and Ophthalmology.
random_paper: 7
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 5.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 6
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spark-therapeutics/spark-therapeutics-2026-06-20T194244.png
security:
- kind: domain-security
  name: Spark Therapeutics Domain Security
  slug: spark-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spark Therapeutics Vulnerability Disclosure
  slug: spark-therapeutics-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: spark-therapeutics
tags:
- Biotechnology
- Pharmaceuticals
- Gene Therapy
- Rare Disease
- Ophthalmology
- Inherited Retinal Disease
- Roche Subsidiary
- Life Sciences
website: https://www.gene.com/spark
---
