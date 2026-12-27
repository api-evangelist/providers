---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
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
api_count: 4
apis:
- description: 'Modeled partner-gated surface for submitting laboratory requisitions (test orders) electronically to Antech''s reference lab from a veterinary PIMS. Carries the ordering clinic, patient, and requested '
  name: Antech Lab Orders API
  provenance: modeled
  slug: antech-diagnostics-lab-orders-api
- description: 'Modeled partner-gated surface for delivering completed diagnostic results back to the ordering PIMS, where they land in the patient''s medical record. Results include analyte values, reference ranges, '
  name: Antech Lab Results API
  provenance: modeled
  slug: antech-diagnostics-lab-results-api
- description: Modeled patient and client demographic exchange that accompanies a requisition - species, breed, sex, and owner details are linked from the PIMS so results map back to the correct animal record. Not a
  name: Antech Patients API
  provenance: modeled
  slug: antech-diagnostics-patients-api
- description: Modeled reference surface exposing Antech's test catalog - test codes, panels, and species/breed reference data - so a PIMS can map its inventory items to the correct Antech tests. Modeled from docume
  name: Antech Reference Data & Test Catalog API
  provenance: modeled
  slug: antech-diagnostics-reference-data-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.antechdiagnostics.com/category/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.antechdiagnostics.com/feed/
- group: auth
  href: https://artifacts.apis.io/antech-diagnostics/security/antech-diagnostics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antech-diagnostics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.antechdiagnostics.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/antech-diagnostics
- group: start
  title: ''
  type: Portal
  url: https://online.antechdiagnostics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.antechdiagnostics.com/reference-lab/healthtracks/
- group: operate
  title: ''
  type: Support
  url: https://antechonlinesupport.freshdesk.com/support/solutions
- group: other
  title: ''
  type: Parent
  url: https://www.mars.com/made-by-mars/petcare
created: '2026-07-05'
description: Antech Diagnostics operates North America's largest veterinary reference laboratory network, plus in-house diagnostic instruments, imaging, and the HealthTracks diagnostics platform. Antech is part of Mars Petcare (Mars Veterinary Health), acquired via Mars' 2017 purchase of VCA. Antech's programmatic surface is a partner-gated laboratory integration API - commonly configured in practice information management systems (PIMS) as "Antech V3" - that lets veterinary software submit lab requisitions to Antech and receive results back into the patient's medical record. There is no public, self-serve developer portal or published API reference; access requires an Antech account and a business / integration partner relationship, authenticated with an Account Number, Username, Password, and Clinic ID. The logical APIs below are modeled from documented PIMS integration behavior (Vetspire, Cornerstone, DaySmart Vet, NaVetor, ezyVet, NectarVet), not from an Antech-published specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/antech-diagnostics.png
layout: provider
modified: '2026-10-06'
name: Antech Diagnostics
nav: Providers
network: true
overview: 'Antech Diagnostics is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Veterinary, Diagnostics, Laboratory, Reference Lab, and Lab Results.


  Antech Diagnostics'' developer surface includes engineering blog, developer portal, documentation, support, and 5 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 11.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antech-diagnostics/antech-diagnostics-2026-07-25T200433.png
security:
- kind: domain-security
  name: Antech Diagnostics Domain Security
  slug: antech-diagnostics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: antech-diagnostics
tags:
- Veterinary
- Diagnostics
- Laboratory
- Reference Lab
- Lab Results
- Animal Health
- PIMS Integration
- Mars Petcare
website: https://www.antechdiagnostics.com/
---
