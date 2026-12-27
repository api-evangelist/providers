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
artifact_total: 12
common:
- group: auth
  href: https://artifacts.apis.io/biontech/security/biontech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biontech-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/biontech-se
- group: company
  title: ''
  type: Website
  url: https://biontech.com/
- group: company
  title: ''
  type: Investors
  url: https://investors.biontech.de/
- group: other
  title: BioNTech for Healthcare Professionals
  type: MedicalAffairs
  url: https://medical.biontech.com/
- group: start
  title: ''
  type: ClinicalTrials
  url: https://clinicaltrials.biontech.com/
- group: company
  title: ''
  type: Careers
  url: https://jobs.biontech.com/
- group: company
  title: ''
  type: News
  url: https://biontech.com/us/en/home/media.html
- group: operate
  title: ''
  type: PressReleases
  url: https://investors.biontech.de/news-releases
- group: company
  title: ''
  type: Blog
  url: https://biontech.com/us/en/home/mediaroom/news.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biontech.com/int/en/home/privacy-statement.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biontech.com/int/en/home/imprint.html
created: '2026-05-23'
description: BioNTech is a Mainz-based biotechnology company that pioneered the use of messenger RNA (mRNA) technology in human therapeutics. Best known for co-developing Comirnaty, the COVID-19 mRNA vaccine with Pfizer, BioNTech is building a broad oncology pipeline across mRNA cancer immunotherapies, next-generation immunomodulators such as the bispecific antibody BNT327, and targeted therapies, as well as continuing infectious disease vaccine development. BioNTech does not currently expose a public developer API; this index captures the company's products, pipeline, clinical trials, and corporate resources as an API Evangelist profile.
features:
- description: Proprietary messenger RNA platform underlying Comirnaty and the company's broader vaccine and oncology pipeline
  name: mRNA Platform
- description: COVID-19 mRNA vaccine co-developed and commercialized in collaboration with Pfizer
  name: Comirnaty
- description: Three complementary modalities across mRNA cancer immunotherapies, next-generation immunomodulators, and targeted therapies
  name: Oncology Pipeline
- description: Next-generation bispecific antibody candidate binding PD-L1 and VEGF-A for synergistic cancer treatment
  name: BNT327
- description: Individualized neoantigen cancer immunotherapies targeting residual tumor cells in adjuvant settings
  name: mRNA Cancer Immunotherapies
- description: Vaccine candidates extending the mRNA platform to additional high-burden infectious diseases
  name: Infectious Diseases Pipeline
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/biontech.png
integrations:
- description: Long-running co-development and commercialization partnership for Comirnaty and other mRNA programs
  name: Pfizer Collaboration
layout: provider
modified: '2026-05-23'
name: BioNTech
nav: Providers
network: true
overview: 'BioNTech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Pharmaceuticals, mRNA, Vaccines, and Oncology.


  BioNTech''s developer surface includes product news, engineering blog, and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 12.1
      score: 6.6
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.34
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biontech/biontech-2026-06-20T173252.png
security:
- kind: domain-security
  name: BioNTech Domain Security
  slug: biontech-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biontech
tags:
- Biotechnology
- Pharmaceuticals
- mRNA
- Vaccines
- Oncology
- Immunotherapy
- Healthcare
use_cases:
- description: Continued supply of Comirnaty COVID-19 vaccine across global markets
  name: COVID-19 Vaccination
- description: 25+ Phase 2/3 oncology clinical trials and 10+ novel combination trials
  name: Cancer Immunotherapy
- description: Application of mRNA platform to rapidly developable vaccines against emerging infectious disease threats
  name: Pandemic Preparedness
- description: Dedicated medical affairs portal providing scientific and clinical data to clinicians
  name: Healthcare Professional Information
website: https://biontech.com/
---
