---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tukey-ai/plans/tukey-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tukey-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tukey-ai/llms/tukey-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tukey-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/tukey-ai/well-known/tukey-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tukey-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tukey-ai/hosts/tukey-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tukey-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tukey-ai/vendors/tukey-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tukey-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tukey.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://tukey.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tukey.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://tukey.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://tukey.ai/sign-in
- group: company
  title: ''
  type: Blog
  url: https://tukey.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tukey.ai/
- group: auth
  href: https://artifacts.apis.io/tukey-ai/security/tukey-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tukey-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tukey.ai/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing common spec endpoints.
  evidence:
  - status: 0
    url: https://api.tukey.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Tukey provides an intelligence layer for serious creators, offering channel intelligence, emerging signals, and evidence. Users can access a free 7‑day trial with no credit card required, and paid plans give generation credits and dialogue turns for content creation.
image: https://tukey.ai/og-image.png
layout: provider
modified: '2026-11-27'
name: Tukey
nav: Providers
network: true
overview: 'Tukey is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Content Creation, Intelligence, and Creator Tools.


  Tukey''s developer surface includes support, pricing, engineering blog, documentation, and 10 more developer resources.'
plans:
- name: Tukey Plans Pricing
  plan_count: 2
  slug: tukey-ai-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 17.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.43
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: derived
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
  name: Tukey Domain Security
  slug: tukey-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tukey-ai
tags:
- Artificial Intelligence
- Productivity
- Content Creation
- Intelligence
- Creator Tools
- Company
website: https://tukey.ai/
---
