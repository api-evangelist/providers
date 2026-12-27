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
  href: https://artifacts.apis.io/avant-garde/security/avant-garde-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avant-garde-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.avantgardehealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.avantgardehealth.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avantgardehealth.com/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://caremeasurement.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/avant-garde-health
- group: other
  href: https://artifacts.apis.io/avant-garde/privacy/avant-garde-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/avant-garde-privacy-policy.yml
created: '2026-07-17'
description: Avant-Garde Health is a healthcare data analytics company that helps hospitals, ambulatory surgery centers (ASCs), and physicians identify cost-reduction and quality-improvement opportunities in surgical care. Its CareMeasurement platform ingests electronic medical record (EMR), financial, and patient-reported outcomes data, combines it with claims data and proprietary algorithms, and applies time-driven activity-based costing (TDABC) so care teams can drill into clinical, financial, and operational detail, benchmark performance across departments and institutions, and drive value-based improvement. Products span surgical cost management, surgical coding optimization, surgical quality and outcomes optimization (ERAS), PACU and OR throughput, and CMS TEAM support. Surfaced as a General Catalyst portfolio company and added to the API Evangelist network; no public developer API surface was found at enrichment time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avant-garde.png
layout: provider
modified: '2026-07-18'
name: Avant-Garde Health
nav: Providers
network: true
overview: 'Avant-Garde Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Analytics, Surgical Cost Management, and Value-Based Care.


  Avant-Garde Health''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/avant-garde/avant-garde-2026-07-25T201905.png
security:
- kind: domain-security
  name: Avant-Garde Health Domain Security
  slug: avant-garde-domain-security
  summary_line: TLSv1.3 · DMARC
slug: avant-garde
tags:
- Company
- Healthcare
- Analytics
- Surgical Cost Management
- Value-Based Care
- Hospitals
- Data Analytics
website: https://www.avantgardehealth.com
---
