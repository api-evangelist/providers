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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Zavo Webhooks
  slug: zavo-webhooks
common:
- group: design
  href: https://artifacts.apis.io/zavo/asyncapi/zavo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zavo-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zavo.ai/
- group: auth
  href: https://artifacts.apis.io/zavo/security/zavo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zavo-trust-center.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zavo.ai
- group: design
  href: https://artifacts.apis.io/zavo/lifecycle/zavo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zavo-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/zavo/hosts/zavo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zavo-hosts.yml
- group: build
  href: https://artifacts.apis.io/zavo/integrations/zavo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zavo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zavo/vendors/zavo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zavo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zavo/security/zavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zavo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zavo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zavo.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zavo.ai/docs/setting-up-your-agent/dashboard-tour
- group: company
  title: ''
  type: Blog
  url: https://zavo.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.zavo.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zavo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zavo.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://zavo.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.zavo.ai/subprocessors
created: '2026-12-24'
description: Zavo (Zavo Inc., a Delaware corporation, with affiliate Zavo Ltd in London) is a Y Combinator-backed AI research lab that benchmarks frontier models on real work in complex domains and sells custom evals, SFT and RLHF data, rubric- and verifier-based RL and simulation RL environments to frontier AI labs. It also runs a dashboard product for building AI voice agents that answer and place phone calls for businesses, which delivers signed after-call webhooks to customer endpoints. Zavo publishes no public REST API.
image: https://zavo.ai/images/logos/zavo-share.png?v=b30d3a0b
layout: provider
modified: '2026-12-24'
name: Zavo
nav: Providers
network: true
overview: 'Zavo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, AI Evaluation, Benchmarks, RLHF, and Training Data.


  The Zavo catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Zavo''s developer surface includes documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Zavo Plans Pricing
  plan_count: 0
  slug: zavo-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Zavo Rate Limits
  slug: zavo-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 17.9
      score: 21.2
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 21.4
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zavo Domain Security
  slug: zavo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zavo Trust Center
  slug: zavo-trust-center
  summary_line: SOC 2, ISO 27701
slug: zavo
tags:
- Artificial Intelligence
- AI Evaluation
- Benchmarks
- RLHF
- Training Data
- Voice Agents
- Webhook
website: https://zavo.ai
---
