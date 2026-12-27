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
  href: https://artifacts.apis.io/integratecloud/hosts/integratecloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/integratecloud-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.integratecloud.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://integratecloud.com/Signup/PrivacyPolicy.aspx
- group: commercial
  title: ''
  type: Pricing
  url: https://integratecloud.com/pricing.aspx
- group: company
  title: ''
  type: Blog
  url: https://blog.integratecloud.com
- group: auth
  href: https://artifacts.apis.io/integratecloud/security/integratecloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/integratecloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://integratecloud.com/
- group: other
  href: https://artifacts.apis.io/integratecloud/privacy/integratecloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/integratecloud-privacy-policy.yml
coverage:
  checked: '2026-10-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite documentation pages being publicly accessible.
  evidence:
  - status: 200
    url: https://integratecloud.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-20'
description: IntegrateCloud provides a unified integration platform that enables businesses to connect, orchestrate, and manage multiple SaaS applications and services through a single API. The solution offers pre-built connectors, data transformation, workflow automation, and real-time monitoring, helping enterprises reduce integration complexity, accelerate time‑to‑market, and maintain data consistency across cloud ecosystems. With robust security, compliance features, and scalable architecture, IntegrateCloud supports organizations of all sizes in building resilient, future‑proof integration strategies.
layout: provider
modified: '2026-10-20'
name: IntegrateCloud
nav: Providers
network: true
overview: 'IntegrateCloud is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Integration, Software-as-a-Service, Automation, and Platform.


  IntegrateCloud''s developer surface includes support, pricing, engineering blog, and 5 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 15.1
      score: 3.7
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 7.5
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/integratecloud/integratecloud-2026-11-03T133913.png
security:
- kind: domain-security
  name: IntegrateCloud Domain Security
  slug: integratecloud-domain-security
  summary_line: TLSv1.3
slug: integratecloud
tags:
- Integration
- Software-as-a-Service
- Automation
- Platform
website: https://integratecloud.com/
---
