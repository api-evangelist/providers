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
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/amicus-therapeutics/security/amicus-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amicus-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amicusrx.com
- group: company
  title: ''
  type: About
  url: https://www.amicusrx.com/about-amicus/
- group: other
  title: ''
  type: Products
  url: https://www.amicusrx.com/our-medicines/
- group: other
  title: ''
  type: Pipeline
  url: https://www.amicusrx.com/our-research-and-pipeline/
- group: start
  title: ''
  type: ClinicalTrials
  url: https://www.amicusrx.com/our-research-and-pipeline/clinical-trials/
- group: other
  title: ''
  type: ExpandedAccess
  url: https://www.amicusrx.com/our-research-and-pipeline/expanded-access-program/
- group: other
  title: ''
  type: PatientAdvocacy
  url: https://www.amicusrx.com/for-patients/patient-advocacy/
- group: other
  title: ''
  type: ProductSite
  url: https://www.galafold.com
- group: other
  title: ''
  type: ProductSite
  url: https://www.pombilitiopfolda.com
- group: other
  title: ''
  type: ParentCompany
  url: https://www.biomarin.com
- group: company
  title: ''
  type: Investors
  url: https://investors.biomarin.com/
- group: company
  title: ''
  type: Careers
  url: https://www.biomarin.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amicus-therapeutics
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/amicus-therapeutics/refs/heads/main/vocabulary/amicus-therapeutics-vocabulary.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/amicus-therapeutics/refs/heads/main/json-ld/amicus-therapeutics-context.jsonld
description: 'Amicus Therapeutics is a global rare disease biotechnology company focused on discovering, developing, and commercializing medicines for people living with genetically defined conditions. Founded in 2002 and headquartered in Princeton, New Jersey, Amicus markets two approved therapies: Galafold (migalastat) — the first and only oral therapy for adults with Fabry disease who have an amenable GLA variant, approved by the European Commission in May 2016 — and the two-component Pombiliti (cipaglucosidase alfa-atga) + Opfolda (miglustat) enzyme replacement / stabilizer combination for adults with late-onset Pompe disease. Amicus operates wholly owned subsidiaries in Australia, Canada, France, Germany, Italy, Japan, the Netherlands, Spain, Switzerland, and the United Kingdom. BioMarin Pharmaceutical Inc. agreed to acquire Amicus in December 2025 for $4.8 billion; the acquisition completed on April 27, 2026 and Amicus now operates as a wholly owned subsidiary of BioMarin, having previously
  traded on NASDAQ under the ticker FOLD. The company maintains no publicly documented commercial developer APIs, SDKs, or GitHub organization; its digital surface is composed of corporate, product, patient-support, and clinical-trial websites.'
examples:
- key_count: 2
  name: Amicus Galafold Medicine Example
  slug: amicus-galafold-medicine-example
- key_count: 2
  name: Amicus Pombiliti Medicine Example
  slug: amicus-pombiliti-medicine-example
- key_count: 2
  name: Amicus Rossella Trial Example
  slug: amicus-rossella-trial-example
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amicus-therapeutics.png
json_schemas:
- name: Amicus Clinical Trial
  property_count: 10
  slug: amicus-clinical-trial
- name: Amicus Medicine
  property_count: 11
  slug: amicus-medicine
json_structures:
- name: Amicus Clinical Trial Structure
  property_count: 0
  slug: amicus-clinical-trial-structure
- name: Amicus Medicine Structure
  property_count: 0
  slug: amicus-medicine-structure
jsonld:
- class_count: 32
  name: Amicus Therapeutics Context
  property_count: 4
  slug: amicus-therapeutics-context
layout: provider
modified: '2026-05-23'
name: Amicus Therapeutics
nav: Providers
network: true
overview: 'Amicus Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, Rare Disease, Genetic Diseases, and Fabry Disease.


  The Amicus Therapeutics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Amicus Therapeutics — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: amicus-therapeutics-jsonschema-spectral-rules
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.3
    catalog_earned_first_party: 0.0
    catalog_gap: 79.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amicus-therapeutics/amicus-therapeutics-2026-06-20T171931.png
security:
- kind: domain-security
  name: Amicus Therapeutics Domain Security
  slug: amicus-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amicus-therapeutics
tags:
- Biotechnology
- Pharmaceuticals
- Rare Disease
- Genetic Diseases
- Fabry Disease
- Pompe Disease
- Lysosomal Storage Disorders
- Enzyme Replacement Therapy
- Pharmacological Chaperones
- Clinical Research
- Life Sciences
- Patient Advocacy
website: https://www.amicusrx.com
---
