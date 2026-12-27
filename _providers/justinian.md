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
  href: https://artifacts.apis.io/justinian/security/justinian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justinian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justinianai.com
created: '2026-07-17'
description: Justinian is an applied AI company, backed by Y Combinator (Summer 2026), building what it calls the first AI-native government affairs firm. Founded by Parth Badhwar (previously Clipbook, The White House, Deloitte's policy team, and the Harris campaign), Justinian helps early-stage companies monitor regulations, lobby policymakers, and win government contracts. The firm operates from San Francisco and Washington, DC, pairing staff drawn from the White House and top lobbying firms with engineering, and frames its mission as rebuilding public-private partnerships in America. Justinian currently presents as a services and product company with a demo-request/contact flow; it does not publish a public developer API, documentation, SDK, or developer portal at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/justinian.png
layout: provider
modified: '2026-07-19'
name: Justinian
nav: Providers
network: true
overview: Justinian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Government Affairs, Artificial Intelligence, and Regulatory Compliance.
random_paper: 21
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.0
      facet: regulatory
      mean: 13.3
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.83
  coverage:
    artifact_dirs: 3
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
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justinian/justinian-2026-07-25T223338.png
security:
- kind: domain-security
  name: Justinian Domain Security
  slug: justinian-domain-security
  summary_line: TLSv1.3 · DMARC
slug: justinian
tags:
- Company
- GovTech
- Government Affairs
- Artificial Intelligence
- Regulatory Compliance
- Lobbying
- Government Contracts
- Public Policy
website: https://justinianai.com
---
