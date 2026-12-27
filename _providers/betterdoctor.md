---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://betterdoctor.com'', ''status'': 301, ''note'': ''declared website redirects to https://questanalytics.com/how-we-help/betterdoctor/ — a different registrable domain (betterdoctor.com -> questanalytics.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  href: https://artifacts.apis.io/betterdoctor/security/betterdoctor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betterdoctor-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/betterdoctor
- group: company
  title: ''
  type: Website
  url: https://betterdoctor.com
created: '2026-07-17'
description: BetterDoctor Inc. was a San Francisco health-technology company (founded 2012) that built a provider data verification and directory-accuracy platform, helping health plans keep their provider directories current while letting clinicians attest to and manage their own practice information. Its original public API surfaced physician, practice-location, specialty, and insurance-plan data for building healthcare provider-directory applications. Backed by 500 Global and Uncork Capital, BetterDoctor was acquired by Quest Analytics, where the product continues as a provider-attestation and network-adequacy service used by 700,000+ healthcare professionals across 360,000+ locations. The standalone developer API has since been retired; betterdoctor.com now redirects to Quest Analytics.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/betterdoctor.png
layout: provider
modified: '2026-07-18'
name: BetterDoctor
nav: Providers
network: true
overview: BetterDoctor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Provider Directory, Health Plans, and Doctors.
random_paper: 17
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.14
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/betterdoctor/betterdoctor-2026-07-25T202808.png
security:
- kind: domain-security
  name: BetterDoctor Domain Security
  slug: betterdoctor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: betterdoctor
tags:
- Company
- Healthcare
- Provider Directory
- Health Plans
- Doctors
- Data Verification
- Network Adequacy
website: https://betterdoctor.com
---
