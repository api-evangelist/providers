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
- group: agent
  href: https://artifacts.apis.io/movedot/llms/movedot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/movedot-llms.txt
- group: other
  href: https://artifacts.apis.io/movedot/hosts/movedot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/movedot-hosts.yml
- group: other
  href: https://artifacts.apis.io/movedot/vendors/movedot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/movedot-vendors.yml
- group: auth
  href: https://artifacts.apis.io/movedot/security/movedot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/movedot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.movedot.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.movedot.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.movedot.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.movedot.ai/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.movedot.ai/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://trust.movedot.ai/graphql
  - status: 200
    url: https://www.movedot.ai/
  reason: partner-login
  state: gated
created: '2026-12-22'
description: MOVEdot provides a platform that enables businesses to integrate and manage mobility solutions, offering APIs for vehicle data, fleet management, and driver analytics. The company focuses on seamless connectivity between automotive hardware and enterprise software, supporting real-time telemetry, route optimization, and compliance reporting. MOVEdot aims to accelerate digital transformation in transportation by delivering secure, scalable, and developer-friendly services.
image: https://www.movedot.com/opengraph-image?v=moveos-nov-2026
layout: provider
modified: '2026-12-22'
name: MOVEdot
nav: Providers
network: true
overview: 'MOVEdot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mobility, Fleet Management, Telemetry, and Developer Platform.


  MOVEdot''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 9.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MOVEdot Domain Security
  slug: movedot-domain-security
  summary_line: TLSv1.3 · DMARC
slug: movedot
tags:
- Mobility
- Fleet Management
- Telemetry
- Developer Platform
website: https://www.movedot.ai/
---
