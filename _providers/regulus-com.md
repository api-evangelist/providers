---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/regulus-com/hosts/regulus-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/regulus-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/regulus-com/integrations/regulus-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/regulus-com-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/regulus-com/security/regulus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/regulus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://regulus.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://regulus.com/privacy.pdf
- group: operate
  title: ''
  type: Support
  url: https://regulus.com/contact
- group: start
  title: ''
  type: Login
  url: https://regulus.com/portal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://regulus.com/privacy.pdf
coverage:
  checked: '2026-12-23'
  detail: The LeC2 product page states a REST API and WebSocket binary protocol for external integration, but documentation is served only through the regulus.com/portal customer sign-in (access by request to Regulus), and no public docs host or contract exists.
  evidence:
  - status: 200
    url: https://regulus.com/products/lec2
  - status: 200
    url: https://regulus.com/portal
  - status: 404
    url: https://regulus.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: 'Regulus (legal entity Regulus Cyber Ltd., Haifa / Tirat Carmel, Israel; backed by Sierra Ventures) builds autonomous counter-drone (counter-UAS) defense systems: the Ring Series GNSS spoofing, passive RF detection and RF jamming platform, the LeC2 command-and-control platform that fuses third-party radars, optical sensors and effectors into one operational picture, and the forthcoming DART kinetic interceptor. LeC2 is described as exposing a REST API and a WebSocket binary protocol for integration with external systems, but that documentation is available only to customers through the Regulus customer portal.'
layout: provider
modified: '2026-12-23'
name: Regulus
nav: Providers
network: true
overview: 'Regulus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Counter-UAS, Drone Defense, Command and Control, Electronic Warfare, and Kinetic Interceptor.


  Regulus'' developer surface includes support and 7 more developer resources.'
plans:
- name: Regulus Plans Pricing
  plan_count: 0
  slug: regulus-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Regulus Rate Limits
  slug: regulus-com-rate-limits
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Regulus Domain Security
  slug: regulus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: regulus-com
tags:
- Counter-UAS
- Drone Defense
- Command and Control
- Electronic Warfare
- Kinetic Interceptor
- Critical Infrastructure
- Military Operations
- Maritime Security
website: https://regulus.com/
---
