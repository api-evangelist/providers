---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
- group: company
  title: ''
  type: Website
  url: https://drenbio.com
- group: operate
  title: ''
  type: Support
  url: https://www.drenbio.com/contact.html
- group: company
  title: ''
  type: Blog
  url: https://www.drenbio.com/news.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drenbio.com/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drenbio.com/termsofuse.html
- group: auth
  href: https://artifacts.apis.io/dren-bio/security/dren-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dren-bio-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/dren-bio/terms/dren-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dren-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dren-bio/privacy/dren-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dren-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dren-bio/eligibility/dren-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dren-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/dren-bio/data-license/dren-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dren-bio-data-license.yml
created: '2026-07-17'
description: Dren Bio is a clinical-stage biopharmaceutical company based in Foster City, California, focused on the discovery and development of novel antibody therapeutics that selectively deplete pathogenic cells and other disease-causing agents. Its proprietary Targeted Myeloid Engager and Phagocytosis Platform is a multispecific, antibody-based technology designed to induce potent depletion of disease-causing agents by engaging a novel phagocytic receptor selectively expressed on myeloid cells. The pipeline spans two first-in-class clinical-stage programs (including DR-01 and DR-0202) plus multiple preclinical and discovery-stage programs across oncology, autoimmune disease, immunology, and neurology. Dren Bio has established strategic collaborations with Pfizer and Sanofi, the latter of which acquired its DR-0201 (SAR448501) bispecific myeloid cell engager program. The company was surfaced as a portfolio company of 8vc and added to the API Evangelist network. It publishes no public
  API or developer surface; this profile captures its identity and public web properties.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dren-bio.png
layout: provider
modified: '2026-07-18'
name: Dren Bio
nav: Providers
network: true
overview: 'Dren Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biopharmaceutical, Biotechnology, Antibody Therapeutics, and Oncology.


  Dren Bio''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.36
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dren-bio/dren-bio-2026-07-25T212402.png
security:
- kind: domain-security
  name: Dren Bio Domain Security
  slug: dren-bio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dren-bio
tags:
- Company
- Biopharmaceutical
- Biotechnology
- Antibody Therapeutics
- Oncology
- Autoimmune
- Immunology
- Neurology
- Drug Development
website: https://drenbio.com
---
