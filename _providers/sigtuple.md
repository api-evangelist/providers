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
  href: https://artifacts.apis.io/sigtuple/security/sigtuple-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigtuple-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigtuple.com
- group: company
  title: ''
  type: Blog
  url: https://sigtuple.com/blogs
- group: operate
  title: ''
  type: Support
  url: https://sigtuple.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sigtuple.com/terms
- group: commercial
  href: https://artifacts.apis.io/sigtuple/terms/sigtuple-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sigtuple-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sigtuple/eligibility/sigtuple-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sigtuple-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sigtuple/data-license/sigtuple-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sigtuple-data-license.yml
created: '2026-07-17'
description: SigTuple Technologies is a medical-technology company that combines artificial intelligence, robotics, microfluidics and high-resolution digital microscopy to automate the microscopic analysis of biological samples across human and veterinary diagnostics. Its product portfolio includes AS76, a CE-IVDR compliant automated digital cell morphology analyzer for peripheral blood smears with true 100X oil immersion; AI100, an FDA- and CE-cleared multi-purpose analyzer for blood smear and urine sediment analysis; and SigVet, an AI point-of-care platform for veterinary clinics. Backed by Accel, the company reports 10+ years of R&D, 27 patents and 350+ deployments globally. As of this enrichment pass SigTuple publishes no public developer/API surface (no docs portal, OpenAPI, /.well-known discovery, or llms.txt were found); this profile captures identity plus a probed domain-security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sigtuple.png
layout: provider
modified: '2026-07-21'
name: SigTuple
nav: Providers
network: true
overview: 'SigTuple is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Diagnostics, and Pathology.


  SigTuple''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigtuple/sigtuple-2026-09-02T155441.png
security:
- kind: domain-security
  name: SigTuple Domain Security
  slug: sigtuple-domain-security
  summary_line: TLSv1.2 · DMARC
slug: sigtuple
tags:
- Company
- Artificial Intelligence
- Healthcare
- Diagnostics
- Pathology
- Medical Devices
- Microscopy
- Machine Learning
website: https://sigtuple.com
---
