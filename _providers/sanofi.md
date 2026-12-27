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
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/sanofi/security/sanofi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sanofi-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sanofi
- group: company
  title: ''
  type: Website
  url: https://www.sanofi.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/sanofi
- group: start
  title: ''
  type: ClinicalTrials
  url: https://www.sanofi.com/en/your-health/clinical-trials-and-results
- group: design
  href: https://artifacts.apis.io/sanofi/vocabulary/sanofi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sanofi-vocabulary.yml
created: '2026-05-05'
description: Sanofi is a French multinational pharmaceutical and healthcare company focused on immunology, oncology, rare diseases, and vaccines, and a leading vaccines manufacturer. Sanofi does not publish a public developer API. Its GitHub organization exists but has no public repositories. The company operates patient assistance and HCP portals as well as clinical trial information services that require authenticated access.
features:
- description: Therapies for rare diseases, multiple sclerosis, and hematology
  name: Specialty Care
- description: Dupixent and broader immunology franchise
  name: Immunology
- description: Sanofi Vaccines is a global leader, including influenza and pediatric vaccines
  name: Vaccines
- description: Sarclisa and oncology pipeline programs
  name: Oncology
- description: Insulin and diabetes portfolio
  name: Diabetes
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sanofi.png
layout: provider
modified: '2026-05-16'
name: Sanofi
nav: Providers
network: true
overview: Sanofi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Pharmaceuticals, Healthcare, Vaccines, and Biotechnology.
random_paper: 0
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 6.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.33
  coverage:
    artifact_dirs: 6
    catalog_earned: 26.5
    catalog_earned_first_party: 0.0
    catalog_gap: 88.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sanofi/sanofi-2026-06-20T193409.png
security:
- kind: domain-security
  name: Sanofi Domain Security
  slug: sanofi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sanofi
tags:
- Pharmaceuticals
- Healthcare
- Vaccines
- Biotechnology
use_cases:
- description: Patients and HCPs find Sanofi trials via clinicaltrials.sanofi.com
  name: Clinical Trial Discovery
- description: Sanofi provides patient assistance programs and adherence services
  name: Patient Support Programs
- description: Sanofi runs HCP portals for prescribing information and medical inquiries
  name: HCP Engagement
website: https://www.sanofi.com/
---
