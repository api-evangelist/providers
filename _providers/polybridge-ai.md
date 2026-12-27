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
api_count: 1
apis:
- description: Embedding foresight via PolyBridge's API as described on their research page.
  name: PolyBridge API
  slug: polybridge-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/polybridge-ai/llms/polybridge-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polybridge-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/polybridge-ai/well-known/polybridge-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/polybridge-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/polybridge-ai/hosts/polybridge-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/polybridge-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/polybridge-ai/vendors/polybridge-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/polybridge-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://polybridge.ai/team
- group: auth
  href: https://artifacts.apis.io/polybridge-ai/security/polybridge-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polybridge-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://polybridge.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://polybridge.ai/research
- group: company
  title: ''
  type: Blog
  url: https://polybridge.ai/research
- group: operate
  title: ''
  type: Support
  url: https://polybridge.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://polybridge.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://polybridge.ai/terms
coverage:
  checked: '2026-11-21'
  detail: PolyBridge's website mentions an API but provides no machine‑readable OpenAPI, GraphQL, or other contract.
  evidence:
  - status: 200
    url: https://polybridge.ai
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PolyBridge provides market‑implied foresight using forward‑dated market data, news and private sources combined into a probabilistic world model. Users can ask conditional and counterfactual questions about future events and receive calibrated probabilities with uncertainty ranges, along with traceable reasoning and source audit trails. Backed by investors such as 20VC and KDX, PolyBridge aims to help enterprises anticipate market shifts and make data‑driven decisions.
image: https://polybridge.ai/media/social/polybridge-market-implied-foresight-hero-2026-10-v1.png
layout: provider
modified: '2026-11-21'
name: PolyBridge
nav: Providers
network: true
overview: 'PolyBridge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Market Intelligence, Forecasting, Probabilistic-Modeling, and Startups.


  PolyBridge''s developer surface includes documentation, engineering blog, support, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PolyBridge Domain Security
  slug: polybridge-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: polybridge-ai
tags:
- Artificial Intelligence
- Market Intelligence
- Forecasting
- Probabilistic-Modeling
- Startups
website: https://polybridge.ai/
---
