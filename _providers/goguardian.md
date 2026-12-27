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
api_count: 3
apis:
- description: Consumer-side roster synchronization. GoGuardian ingests organizations (OUs), students, teachers, guardians, classes, and enrollments from a district's Student Information System via the OneRoster 1.1
  name: GoGuardian Rostering Integration (OneRoster / Clever / ClassLink)
  slug: goguardian-rostering-integration
- description: 'GoGuardian maintains a developer / integration documentation portal at based.goguardian.com ("GoGuardian Based Docs"). Access to GoGuardian''s outbound developer surface is partner-gated - there is no '
  name: GoGuardian Based Developer / Partner API
  slug: goguardian-based-developer-api
- description: 'GoGuardian Beacon analyzes student browsing (and, via a Google Docs API integration, document) activity to detect signals of suicide, self-harm, and other safety risk, then routes time-stamped alerts '
  name: GoGuardian Beacon Alerts (Student Safety)
  slug: goguardian-beacon-alerts
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/goguardian/security/goguardian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goguardian-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goguardian
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/goguardian
- group: company
  title: ''
  type: Website
  url: https://www.goguardian.com/
- group: docs
  title: ''
  type: Documentation
  url: https://based.goguardian.com/
- group: operate
  title: ''
  type: Support
  url: https://support.goguardian.com/s/
- group: company
  title: ''
  type: Website
  url: https://www.goguardian.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.goguardian.com/blog
created: '2026-07-04'
description: GoGuardian is a K-12 education technology company whose suite - Admin (DNS and device content filtering for CIPA compliance), Teacher (classroom management and student engagement), and Beacon (student safety and self-harm / suicide risk detection) - is administered through web dashboards rather than a broadly published public API. GoGuardian's integration model is primarily roster ingestion - it syncs organizations, students, teachers, guardians, and classes from district Student Information Systems via the IMS Global / 1EdTech OneRoster 1.1 REST API (using a Consumer ID / Secret and a OneRoster URL), Clever, ClassLink, and Google Classroom, and it consumes Google Workspace admin APIs on the district's behalf. A developer / partner documentation portal exists at based.goguardian.com ("GoGuardian Based Docs"), but GoGuardian's own outbound developer API surface is partner-gated and not openly published. The API entries below are honestly modeled logical surfaces, not a confirmed
  public REST catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/goguardian.png
layout: provider
modified: '2026-07-04'
name: GoGuardian
nav: Providers
network: true
overview: 'GoGuardian is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, K-12, Content Filtering, and Classroom Management.


  GoGuardian''s developer surface includes documentation, support, engineering blog, and 5 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.61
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
    developer_ergonomics: 2.3
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goguardian/goguardian-2026-07-25T220010.png
security:
- kind: domain-security
  name: GoGuardian Domain Security
  slug: goguardian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: goguardian
tags:
- Education
- EdTech
- K-12
- Content Filtering
- Classroom Management
- Student Safety
- Rostering
- OneRoster
- Partner API
website: https://www.goguardian.com/
---
