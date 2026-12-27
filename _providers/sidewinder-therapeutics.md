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
  href: https://artifacts.apis.io/sidewinder-therapeutics/security/sidewinder-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sidewinder-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sidewinderbio.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sidewinderbio.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sidewinderbio.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://sidewinderbio.com/#news
- group: operate
  title: ''
  type: Support
  url: https://sidewinderbio.com/#contact
- group: commercial
  href: https://artifacts.apis.io/sidewinder-therapeutics/terms/sidewinder-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sidewinder-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sidewinder-therapeutics/privacy/sidewinder-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sidewinder-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sidewinder-therapeutics/eligibility/sidewinder-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sidewinder-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sidewinder-therapeutics/data-license/sidewinder-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sidewinder-therapeutics-data-license.yml
created: '2026-07-17'
description: Sidewinder Therapeutics is a clinical-stage biopharmaceutical company founded in 2023 and headquartered in San Diego, developing a new generation of precision bispecific antibody-drug conjugates (ADCs) for the treatment of solid tumors. Its engineered biologics bind two complexed targets simultaneously to increase tumor specificity, driving internalization of the antibody-receptor complex and its cytotoxic payload, with the goal of expanding the therapeutic window for hard-to-treat cancers such as colorectal, lung, and head-and-neck squamous cell carcinomas. The company raised an oversubscribed $137M Series B in 2026 (co-led by Frazier Life Sciences and Novartis Venture Fund, with DCVC Bio, OrbiMed, and others) and is advancing its bispecific ADC programs toward clinical development. Sidewinder is a biopharma research company and publishes no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sidewinder-therapeutics.png
layout: provider
modified: '2026-07-21'
name: Sidewinder Therapeutics
nav: Providers
network: true
overview: 'Sidewinder Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Oncology, and Antibody-Drug Conjugates.


  Sidewinder Therapeutics'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 11.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 3.5
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sidewinder-therapeutics/sidewinder-therapeutics-2026-09-02T155400.png
security:
- kind: domain-security
  name: Sidewinder Therapeutics Domain Security
  slug: sidewinder-therapeutics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sidewinder-therapeutics
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Oncology
- Antibody-Drug Conjugates
- Cancer Therapeutics
- Life Sciences
- Drug Development
website: https://sidewinderbio.com/
---
