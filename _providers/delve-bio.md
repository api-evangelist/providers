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
  href: https://artifacts.apis.io/delve-bio/security/delve-bio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/delve-bio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.delve.bio
- group: start
  title: ''
  type: GettingStarted
  url: https://www.delve.bio/start/
- group: operate
  title: ''
  type: Support
  url: https://www.delve.bio/company/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.delve.bio/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/delvebio
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.delve.bio/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.delve.bio/terms/
- group: commercial
  href: https://artifacts.apis.io/delve-bio/terms/delve-bio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/delve-bio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/delve-bio/privacy/delve-bio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/delve-bio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/delve-bio/eligibility/delve-bio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/delve-bio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/delve-bio/ai-preferences/delve-bio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/delve-bio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/delve-bio/data-license/delve-bio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/delve-bio-data-license.yml
created: '2026-07-17'
description: Delve Bio is a genomic diagnostics company commercializing clinical metagenomic next-generation sequencing (mNGS) for infectious disease diagnosis. Its flagship test, Delve Detect, analyzes all nucleic acids in a single cerebrospinal fluid sample to simultaneously detect bacteria, viruses, fungi, and parasites, screening against a curated database of more than 68,000 pathogen species to diagnose meningitis and encephalitis with results in roughly 48 hours. The company is the exclusive licensee of the University of California San Francisco (UCSF) mNGS technology developed at the Center for Next-Gen Precision Diagnostics, founded by Charles Chiu, Joe DeRisi, Michael Wilson, Pardis Sabeti, and Matthew Meyerson, and backed by investors including GV. Delve Bio operates as a CAP/CLIA-certified clinical laboratory serving labs and clinicians; it exposes no public developer API surface. Added to the API Evangelist network as a gv portfolio lead.
image: https://www.delve.bio/wp-content/uploads/2025/05/Delve.webp
layout: provider
modified: '2026-07-18'
name: Delve Bio
nav: Providers
network: true
overview: 'Delve Bio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Diagnostics, Metagenomics, and Infectious Disease.


  Delve Bio''s developer surface includes getting-started guide, support, engineering blog, and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/delve-bio/delve-bio-2026-07-25T211701.png
security:
- kind: domain-security
  name: Delve Bio Domain Security
  slug: delve-bio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: delve-bio
tags:
- Company
- Life Sciences
- Diagnostics
- Metagenomics
- Infectious Disease
- Genomics
- Next-Generation Sequencing
- Precision Medicine
- Clinical Laboratory
website: https://www.delve.bio
---
