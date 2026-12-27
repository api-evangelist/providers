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
- group: other
  href: https://artifacts.apis.io/observant-ai/hosts/observant-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/observant-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/observant-ai/vendors/observant-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/observant-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/observant-ai/security/observant-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observant-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.observantai.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.observantai.com/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.observantai.com/terms-of-service.html
- group: operate
  title: ''
  type: Support
  url: https://www.observantai.com/contact.html
- group: company
  title: ''
  type: About
  url: https://www.observantai.com/about-us.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/observant-ai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/observantai
coverage:
  checked: '2026-12-23'
  detail: Observant AI sells an iPhone driver-attention app and web fleet dashboard through a Calendly demo request; none of the eight pages on www.observantai.com mention an API, SDK, webhook or developer docs, and docs.observantai.com answers only a Cloudflare 1014 error.
  evidence:
  - status: 200
    url: https://www.observantai.com
  - status: 200
    url: https://www.observantai.com/fleet-operations.html
  - status: 404
    url: https://www.observantai.com/openapi.json
  - status: 404
    url: https://www.observantai.com/llms.txt
  - status: 403
    url: https://docs.observantai.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Observant AI is a Y Combinator-backed company building driver attention monitoring and fleet safety tools for autonomous vehicle fleets. Its iPhone-based system uses the TrueDepth sensor to detect unsafe driving on the device and send real-time alerts to drivers and fleet managers, paired with a web dashboard offering live video streaming, event review and a hands-free intercom between fleet managers and drivers. It does not publish a public API, SDK or developer documentation.
image: https://uploads-ssl.webflow.com/6503e8a73282a9a2dfa90948/6536050c2845a4410a804ae6_ford_av.jpg
layout: provider
modified: '2026-12-23'
name: Observant AI
nav: Providers
network: true
overview: 'Observant AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Autonomous Vehicles, Fleet Management, Driver Monitoring, and Safety.


  Observant AI''s developer surface includes support and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.08
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Observant AI Domain Security
  slug: observant-ai-domain-security
  summary_line: TLSv1.2 · DMARC
slug: observant-ai
tags:
- Company
- Autonomous Vehicles
- Fleet Management
- Driver Monitoring
- Safety
- Computer Vision
- Transportation
website: https://www.observantai.com
---
