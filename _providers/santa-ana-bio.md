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
  href: https://artifacts.apis.io/santa-ana-bio/security/santa-ana-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/santa-ana-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.santaana.bio/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.santaana.bio/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.santaana.bio/terms-of-use/
- group: company
  title: ''
  type: Careers
  url: https://www.santaana.bio/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/santaanabio/
- group: commercial
  href: https://artifacts.apis.io/santa-ana-bio/terms/santa-ana-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/santa-ana-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/santa-ana-bio/privacy/santa-ana-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/santa-ana-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/santa-ana-bio/eligibility/santa-ana-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/santa-ana-bio-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/santa-ana-bio/data-license/santa-ana-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/santa-ana-bio-data-license.yml
created: '2026-07-17'
description: Santa Ana Bio is a precision immunology company developing targeted therapies to stop autoimmune and inflammatory disease at the source. The company pairs a multi-omics discovery platform (integrating genomic, transcriptomic, and proteomic data) with a pipeline of bispecific and multi-specific antibody and antibody-drug-conjugate programs (SAB01, SAB05, SAB06) advancing toward IND submissions across 2026-2027. Backed by a16z and GV, it was added to the API Evangelist network as a portfolio company. It publishes a corporate and careers website but no public developer, API, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/santa-ana-bio.png
layout: provider
modified: '2026-07-21'
name: Santa Ana Bio
nav: Providers
network: true
overview: Santa Ana Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Immunology, Autoimmune Disease, and Drug Discovery.
random_paper: 3
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.12
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/santa-ana-bio/santa-ana-bio-2026-09-02T154402.png
security:
- kind: domain-security
  name: Santa Ana Bio Domain Security
  slug: santa-ana-bio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: santa-ana-bio
tags:
- Company
- Biotechnology
- Immunology
- Autoimmune Disease
- Drug Discovery
- Precision Medicine
- Multiomics
- Therapeutics
- Autoimmune
website: https://www.santaana.bio/
---
