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
- group: other
  title: Labcorp
  type: ParentCompany
  url: https://apis.io/providers/labcorp/
- group: auth
  href: https://artifacts.apis.io/covance/security/covance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortrea.com
- group: company
  title: ''
  type: LegacyWebsite
  url: https://www.covance.com
- group: other
  title: ''
  type: LabcorpDrugDevelopment
  url: https://drugdevelopment.labcorp.com/
- group: company
  title: ''
  type: About
  url: https://www.fortrea.com/about-us
- group: build
  title: ''
  type: ClinicalDevelopment
  url: https://www.fortrea.com/services
- group: operate
  title: ''
  type: ContactSales
  url: https://www.fortrea.com/contact-us
- group: company
  title: ''
  type: LinkedInFortrea
  url: https://www.linkedin.com/company/fortrea/
- group: company
  title: ''
  type: LinkedInCovance
  url: https://www.linkedin.com/company/covancedrugdevelopment
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fortrea.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fortrea.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://www.fortrea.com/insights
created: '2024-01-01'
description: Covance was a contract research organization (CRO) acquired by Labcorp in 2015 and rebranded as Labcorp Drug Development in 2021. In 2023, the clinical development business was spun off as Fortrea, an independent CRO headquartered in Durham, North Carolina, operating in 90+ countries and serving the pharmaceutical, biotechnology, and medical device industries with clinical trial management, central laboratory, and bioanalytical services. No public API or developer portal is currently published; integrations are arranged through sponsor and partner agreements.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/covance.png
layout: provider
modified: '2026-04-28'
name: Covance (Fortrea)
nav: Providers
network: true
overview: 'Covance (Fortrea) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Bioanalytical, Biotechnology, Central Laboratory, Clinical Development, and Clinical Trials.


  Covance (Fortrea)''s developer surface includes engineering blog and 12 more developer resources.'
press:
- date: ''
  title: Covance Inc. Board Authorizes $250 Million Stock Buyback
  url: https://www.biospace.com/covance-inc-board-authorizes-250-million-stock-buyback
- date: ''
  title: Covance and Lilly Reach Strategic Agreement
  url: https://www.appliedclinicaltrialsonline.com/view/covance-and-lilly-reach-strategic-agreement
- date: ''
  title: Covance – Specialized IT Services Provider
  url: https://covance.ai/
- date: ''
  title: Covance Announces Plans to Build New Drug Development ...
  url: https://www.fiercebiotech.com/biotech/covance-announces-plans-to-build-new-drug-development-facility-prince-william-county
- date: ''
  title: Covance and Definiens Collaborate to Integrate Digital ...
  url: https://ir.labcorp.com/news-releases/news-release-details/covance-and-definiens-collaborate-integrate-digital-pathology
random_paper: 15
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
  coverage:
    artifact_dirs: 7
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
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
screenshot: https://apis.io/screenshots/covance/covance-2026-06-20T175114.png
security:
- kind: domain-security
  name: Covance (Fortrea) Domain Security
  slug: covance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: covance
tags:
- Bioanalytical
- Biotechnology
- Central Laboratory
- Clinical Development
- Clinical Trials
- Contract Research Organization
- CRO
- Drug Development
- Pharmaceuticals
website: https://www.fortrea.com
---
