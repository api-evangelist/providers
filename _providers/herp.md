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
  href: https://artifacts.apis.io/herp/security/herp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/herp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://herp.co.jp/
- group: company
  title: ''
  type: About
  url: https://herp.co.jp/company
- group: docs
  title: ''
  type: Documentation
  url: https://help.herp.cloud/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.herp.cloud/
- group: company
  title: ''
  type: Blog
  url: https://note.herp.co.jp/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/herp-inc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://herp.co.jp/privacy
- group: other
  href: https://artifacts.apis.io/herp/privacy/herp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/herp-privacy-policy.yml
created: '2026-07-17'
description: HERP Inc. (株式会社HERP) is a Japanese HR Tech company whose mission is "採用を変え、日本を強く。" (change recruiting, strengthen Japan). It builds HERP Hire, an AI-era applicant tracking and recruitment management system (ATS) known for "scrum recruiting", alongside ジョブミル (Jobmill) for recruiting agents and HERP Career, a startup-focused job-change service. HERP Hire integrates with job boards and tools such as Zoom, Google Calendar and Slack, and exposes the "HERP Hire API" (generally available from 2026-02-03 to paying customers) for member assignment and application management. HERP was surfaced as a portfolio company of dcm-ventures and added to the API Evangelist network.
image: https://storage.googleapis.com/production-os-assets/assets/26d5b71a-cd89-4fbb-9fe4-6cd0296a1f56
layout: provider
modified: '2026-07-19'
name: HERP
nav: Providers
network: true
overview: 'HERP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Human Resources, Recruiting, and Applicant Tracking.


  HERP''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.94
      facet: regulatory
      mean: 18.8
      score: 5.9
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/herp/herp-2026-07-25T221058.png
security:
- kind: domain-security
  name: HERP Domain Security
  slug: herp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: herp
tags:
- Company
- Enterprise
- Human Resources
- Recruiting
- Applicant Tracking
- Software-as-a-Service
- Japan
website: https://herp.co.jp/
---
