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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Credit Card Rewards Database API
  name: StackEasy API
  slug: stackeasy-api
- baseURL: https://data.stackeasy.ai
  baseurl_source: declared
  description: 'StackEasy API as documented publicly: 8 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: StackEasy API
  slug: stackeasy-ai-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/stackeasy-ai/rules/stackeasy-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/stackeasy-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/stackeasy-ai/vocabulary/stackeasy-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stackeasy-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/stackeasy-ai/conformance/stackeasy-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stackeasy-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stackeasy-ai/llms/stackeasy-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stackeasy-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/stackeasy-ai/well-known/stackeasy-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stackeasy-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stackeasy-ai/hosts/stackeasy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stackeasy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stackeasy-ai/vendors/stackeasy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stackeasy-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.stackeasy.ai/
- group: start
  title: ''
  type: Login
  url: https://app.stackeasy.ai/user/auth/login
- group: auth
  href: https://artifacts.apis.io/stackeasy-ai/security/stackeasy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stackeasy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stackeasy.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.stackeasy.ai/developers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stackeasy.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stackeasy.ai/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.stackeasy.ai/blog
coverage:
  checked: '2026-11-25'
  detail: OpenAPI spec at https://api.stackeasy.ai/openapi.json returns 401 Unauthorized, requiring a project ID.
  evidence:
  - status: 401
    url: https://api.stackeasy.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-25'
description: StackEasy is a fintech platform that helps users manage multiple credit cards, track rewards, optimize 0% APR windows, and monitor utilization. Founded in 2025, it offers a dashboard, browser extension, and AI integrations, charging $25/month after a 14‑day free trial.
image: https://t.stackeasy.ai/tiktok-slides/og-image-v6.png
layout: provider
modified: '2026-11-25'
name: StackEasy
nav: Providers
network: true
overview: 'StackEasy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Credit Cards, Rewards, Dashboards, and Artificial Intelligence.


  The StackEasy catalog on APIs.io includes 1 Spectral governance ruleset.


  StackEasy''s developer surface includes support, documentation, engineering blog, and 12 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: StackEasy API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: stackeasy-ai-rules
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 19.5
      score: 17.0
      weight: 0.15
    base: 20.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StackEasy Domain Security
  slug: stackeasy-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stackeasy-ai
tags:
- Fintech
- Credit Cards
- Rewards
- Dashboards
- Artificial Intelligence
website: https://stackeasy.ai/
---
