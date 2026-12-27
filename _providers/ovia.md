---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://wepow.com'', ''status'': 301, ''note'': ''declared website redirects to https://harver.com/ — a different registrable domain (wepow.com -> harver.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://wepow.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://harver.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/ovia/llms/ovia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovia-llms.txt
- group: agent
  href: https://artifacts.apis.io/ovia/well-known/ovia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ovia-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ovia/well-known/ovia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ovia-security.txt
- group: auth
  href: https://artifacts.apis.io/ovia/security/ovia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovia-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ovia/security/ovia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ovia-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://wepow.com/.well-known/security.txt
created: '2026-07-17'
description: OVIA is listed via wepow.com, the domain of Wepow, a video-interviewing and candidate-assessment startup backed by 500 Global. Wepow is now part of Harver, a Talent Intelligence platform offering pre-employment assessments, automated interview scheduling, video interviewing, game-based assessments (pymetrics), and reference checking (Checkster). wepow.com 301-redirects to harver.com, and the served /.well-known documents and llms.txt are Harver's. This entry has no independent, self-service public API surface; enrichment captured the live security, well-known, and AI-governance signals published on the domain.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ovia.png
layout: provider
modified: '2026-07-20'
name: OVIA
nav: Providers
network: true
overview: OVIA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Assessment, Video Interviewing, and Human Resources.
random_paper: 31
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 18.8
      score: 17.0
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ovia/ovia-2026-08-07T191144.png
security:
- kind: domain-security
  name: OVIA Domain Security
  slug: ovia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OVIA Vulnerability Disclosure
  slug: ovia-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ovia
tags:
- Company
- Recruiting
- Talent Assessment
- Video Interviewing
- Human Resources
- Hiring
website: https://wepow.com
---
