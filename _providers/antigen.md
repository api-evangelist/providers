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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/antigen/security/antigen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/antigen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://antigen.sh/
- group: start
  title: ''
  type: Login
  url: https://platform.antigen.sh/
- group: company
  title: ''
  type: Blog
  url: https://antigen.sh/research
- group: operate
  title: ''
  type: Support
  url: https://antigen.sh/demo
created: '2026-07-17'
description: Antigen is an AI-powered continuous offensive security platform for the enterprise. It deploys autonomous AI penetration-testing agents against production systems every night, maps and exploits the full attack surface, and pairs the automated testing with a monthly human red-team assessment. Findings ship with reproduction steps and remediation guidance delivered directly into engineering tools such as GitHub and Linear. Antigen serves financial services, healthcare, retail, and government sectors, and is a Y Combinator (Fall 2025) company backed by Lightspeed, DST Global, and Susa Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/antigen.png
layout: provider
modified: '2026-07-17'
name: Antigen
nav: Providers
network: true
overview: 'Antigen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Penetration Testing, and Offensive Security.


  Antigen''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.55
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/antigen/antigen-2026-07-25T200416.png
security:
- kind: domain-security
  name: Antigen Domain Security
  slug: antigen-domain-security
  summary_line: TLSv1.3 · DMARC
slug: antigen
tags:
- Company
- Security
- Cybersecurity
- Penetration Testing
- Offensive Security
- Red Team
- Artificial Intelligence
- Vulnerability Management
website: https://antigen.sh/
---
