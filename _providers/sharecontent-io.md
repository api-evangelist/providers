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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/sharecontent-io/llms/sharecontent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sharecontent-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/sharecontent-io/well-known/sharecontent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sharecontent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/sharecontent-io/hosts/sharecontent-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sharecontent-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharecontent.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharecontent.io/privacy
- group: start
  title: ''
  type: Login
  url: https://sharecontent.io/login
- group: auth
  href: https://artifacts.apis.io/sharecontent-io/security/sharecontent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharecontent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharecontent.io/
coverage:
  checked: '2026-11-24'
  detail: No public API specification or documentation was found; attempts to fetch OpenAPI files and the advertised api-docs page all returned 404.
  evidence:
  - status: 404
    url: https://api.sharecontent.io/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: ShareContent provides a URL shortening and link management platform that enables users to create short, trackable links with analytics, custom domains, QR codes, password protection, expiration, and UTM parameters. It serves creators, marketers, freelancers, and businesses by offering free and paid plans, integrations with tools like VS Code and WhatsApp, and detailed engagement metrics for shared content.
image: https://sharecontent.io/images/logo.svg
layout: provider
modified: '2026-11-24'
name: ShareContent
nav: Providers
network: true
overview: ShareContent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include URL Shortening, Link Management, Analytics, Marketing, and Software-as-a-Service.
random_paper: 35
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.4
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ShareContent Domain Security
  slug: sharecontent-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sharecontent-io
tags:
- URL Shortening
- Link Management
- Analytics
- Marketing
- Software-as-a-Service
website: https://sharecontent.io/
---
