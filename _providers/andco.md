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
    consent_identity: signal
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.useandco.com/blog
- group: auth
  href: https://artifacts.apis.io/andco/security/andco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.useandco.com
- group: start
  title: ''
  type: Login
  url: https://app.useandco.com
- group: agent
  href: https://artifacts.apis.io/andco/llms/andco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/andco-llms.txt
created: '2026-07-17'
description: Andco is a Y Combinator (Spring 2026) startup building an AI-agent platform that automates the pre-litigation case workup process for personal injury law firms. Its agents retrieve and synthesize case documents across fax, phone, email, mail, web portal, and SMS channels, including police and accident reports, insurance coverage verification, medical records, and medical bills, then draft demand letters and calculate damages. Andco covers auto accident, premises liability, medical malpractice, workplace injury, and mass tort practice areas, offering same-day go-live and a free trial on the first case. This profile was surfaced from Andco's Y Combinator portfolio listing and enriched by the API Evangelist pipeline; Andco publishes no public API, developer portal, or machine-readable specification at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/andco.png
layout: provider
modified: '2026-10-06'
name: Andco
nav: Providers
network: true
overview: 'Andco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal Tech, Personal Injury, Legal, and AI Agents.


  Andco''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andco/andco-2026-07-25T200218.png
security:
- kind: domain-security
  name: Andco Domain Security
  slug: andco-domain-security
  summary_line: TLSv1.3 · DMARC
slug: andco
tags:
- Company
- Legal Tech
- Personal Injury
- Legal
- AI Agents
- Document Automation
- Y Combinator
website: https://www.useandco.com
---
