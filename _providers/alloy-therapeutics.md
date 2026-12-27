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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/alloy-therapeutics/security/alloy-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alloy-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alloytx.com/
- group: company
  title: ''
  type: Blog
  url: https://alloytx.com/about/news-and-events/
- group: operate
  title: ''
  type: Support
  url: https://alloytx.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alloytx.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alloytx.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/alloy-therapeutics/terms/alloy-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alloy-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alloy-therapeutics/privacy/alloy-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alloy-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alloy-therapeutics/eligibility/alloy-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alloy-therapeutics-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/alloy-therapeutics/data-license/alloy-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alloy-therapeutics-data-license.yml
created: '2026-07-17'
description: Alloy Therapeutics is a biotechnology ecosystem company operating as a Product Development Organization that partners across discovery, preclinical, and clinical development. It combines proprietary AI/ML, real-world data, and tech-enabled scientific services across multiple therapeutic modalities, including monoclonal and bispecific antibodies, TCR mimics, genetic medicines (cyclic RNA and oligonucleotide design), and cell-therapy pharmacology. Alloy is known for its transgenic antibody-discovery platforms (the ATX-Gx mouse series) and licenses reagents, platforms, and services to pharmaceutical and biotech partners rather than exposing a public developer API. Surfaced as a portfolio company of 8vc and added to the API Evangelist network for enrichment.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alloy-therapeutics.png
layout: provider
modified: '2026-07-17'
name: Alloy Therapeutics
nav: Providers
network: true
overview: 'Alloy Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Drug Discovery, Antibody Discovery, and Genetic Medicine.


  Alloy Therapeutics'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.32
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alloy-therapeutics/alloy-therapeutics-2026-07-25T195712.png
security:
- kind: domain-security
  name: Alloy Therapeutics Domain Security
  slug: alloy-therapeutics-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: alloy-therapeutics
tags:
- Company
- Biotechnology
- Drug Discovery
- Antibody Discovery
- Genetic Medicine
- Artificial Intelligence
- Life Sciences
- Pharmaceuticals
website: https://alloytx.com/
---
