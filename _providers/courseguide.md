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
  href: https://artifacts.apis.io/courseguide/security/courseguide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/courseguide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coursereport.com
- group: company
  title: ''
  type: Blog
  url: https://coursereport.com/blog
created: '2026-07-17'
description: CourseGuide is a portfolio-lead company in the API Evangelist network, surfaced from the 500 Global portfolio and mapped to coursereport.com. Course Report is a consumer-facing education platform that helps prospective students discover, compare, and review coding bootcamps, certification courses, and professional training programs, aggregating 900+ programs and tens of thousands of alumni reviews alongside rankings, career-matching tools, and guidance content. No public API, developer portal, or machine-readable API surface was found during enrichment; this profile remains a lead with only domain-security posture and public web properties captured.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/courseguide.png
layout: provider
modified: '2026-07-18'
name: CourseGuide
nav: Providers
network: true
overview: 'CourseGuide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Bootcamps, Training, and Reviews.


  CourseGuide''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.02
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/courseguide/courseguide-2026-07-25T210519.png
security:
- kind: domain-security
  name: CourseGuide Domain Security
  slug: courseguide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: courseguide
tags:
- Company
- Education
- Bootcamps
- Training
- Reviews
- Careers
website: https://coursereport.com
---
