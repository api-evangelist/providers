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
api_count: 1
apis:
- description: API for merchants to integrate reward programs, retrieve member data, and manage offers.
  name: Advantage Club API
  slug: advantage-club-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/advantage-club/well-known/advantage-club-app-advantageclub-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/advantage-club-app-advantageclub-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/advantage-club/well-known/advantage-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advantage-club-well-known.yml
- group: design
  href: https://artifacts.apis.io/advantage-club/conformance/advantage-club-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advantage-club-conformance.yml
- group: agent
  href: https://artifacts.apis.io/advantage-club/llms/advantage-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advantage-club-llms.txt
- group: other
  href: https://artifacts.apis.io/advantage-club/hosts/advantage-club-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advantage-club-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.advantageclub.ai/pages/terms_and_conditions
- group: start
  title: ''
  type: Login
  url: https://app.advantageclub.ai/login
- group: company
  title: ''
  type: Blog
  url: https://blog.advantageclub.co/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.advantageclub.co/
- group: auth
  href: https://artifacts.apis.io/advantage-club/security/advantage-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advantage-club-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.advantageclub.co
coverage:
  checked: '2026-12-07'
  detail: Developer portal provides only HTML pages without OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contracts.
  evidence:
  - status: 200
    url: https://dev.advantageclub.co/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Advantage Club is a loyalty and rewards platform that partners with businesses to offer members exclusive discounts, experiences, and personalized offers. Founded as part of Y Combinator’s cohort, the company provides an API for merchants to integrate reward programs, retrieve member data, and manage offers. The platform emphasizes data‑driven personalization and seamless integration across web and mobile applications, aiming to increase customer engagement and retention for its partners. It supports multiple integration methods, detailed analytics, and a developer portal with comprehensive documentation, enabling partners to quickly launch and scale reward experiences for their customers.
layout: provider
modified: '2026-12-06'
name: Advantage Club
nav: Providers
network: true
overview: 'Advantage Club is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Loyalty, Rewards, Marketing, Customer Engagement, and Company.


  Advantage Club''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.78
  coverage:
    artifact_dirs: 12
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 15.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advantage-club/advantage-club-2026-12-08T091252.png
security:
- kind: domain-security
  name: Advantage Club Domain Security
  slug: advantage-club-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: advantage-club
tags:
- Loyalty
- Rewards
- Marketing
- Customer Engagement
- Company
website: https://www.advantageclub.co
---
