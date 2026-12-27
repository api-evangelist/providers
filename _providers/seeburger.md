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
- description: Online help portal for SEEBURGER Cloud services, providing documentation and guides.
  name: SEEBURGER Cloud Help
  slug: seeburger-cloud-help
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.seeburger.com/feed/
- group: agent
  href: https://artifacts.apis.io/seeburger/llms/seeburger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seeburger-llms.txt
- group: other
  href: https://artifacts.apis.io/seeburger/hosts/seeburger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seeburger-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seeburger.com/legal-notice
- group: commercial
  title: ''
  type: Pricing
  url: https://blog.seeburger.com/plans-are-being-discussed-to-introduce-a-b2b-e-invoicing-mandate-in-germany/
- group: company
  title: ''
  type: Blog
  url: https://blog.seeburger.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.cloud.seeburger.com/
- group: auth
  href: https://artifacts.apis.io/seeburger/security/seeburger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seeburger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seeburger.com
coverage:
  checked: '2026-10-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on api.seeburger.com or docs host.
  evidence:
  - status: 0
    url: https://api.seeburger.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: SEEBURGER provides a comprehensive Business Integration Suite (BIS) platform that enables enterprises to integrate applications, data, and processes across cloud, on‑premise, and hybrid environments. Their solutions include managed file transfer, B2B EDI, API integration, AI‑orchestrated workflows, and industry‑specific cloud services, helping customers automate and scale digital business operations.
image: https://www.seeburger.com/fileadmin/images/social-media/social-media-default-image.png
layout: provider
modified: '2026-10-06'
name: SEEBURGER
nav: Providers
network: true
overview: 'SEEBURGER is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Cloud, and B2B.


  SEEBURGER''s developer surface includes pricing, engineering blog, documentation, and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seeburger/seeburger-2026-10-11T125640.png
security:
- kind: domain-security
  name: SEEBURGER Domain Security
  slug: seeburger-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seeburger
tags:
- Company
- Integration
- Cloud
- B2B
website: https://www.seeburger.com
---
