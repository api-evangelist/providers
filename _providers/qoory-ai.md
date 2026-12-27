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
    consent_identity: signal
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
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Qoory provides a market intelligence API, but no machine‑readable contract was found.
  name: Qoory API
  slug: qoory-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qoory-ai/llms/qoory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qoory-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/qoory-ai/well-known/qoory-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qoory-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/qoory-ai/hosts/qoory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qoory-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/qoory-ai/vendors/qoory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qoory-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qoory-ai/security/qoory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qoory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qoory.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://www.qoory.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://www.qoory.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.qoory.ai/why
- group: company
  title: ''
  type: Blog
  url: https://www.qoory.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qoory.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qoory.ai/privacy
coverage:
  checked: '2026-11-22'
  detail: Docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec was found despite probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.qoory.ai/openapi.json
  - status: 404
    url: https://api.qoory.ai/openapi.yaml
  - status: 404
    url: https://api.qoory.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: Qoory is an intelligence engine for crypto and stock markets, providing live market, entity, funding, news, social, and on‑chain signals turned into cited answers and public research pages. It offers a Web3 dashboard with alerts, automations, trading tools, and AI‑driven insights, aiming to give investors, analysts, builders, and curious users contextual, accountable research without hopping across multiple tabs. The platform emphasizes transparency, source citations, and correction mechanisms, and explicitly does not provide financial, legal, or tax advice.
layout: provider
modified: '2026-11-22'
name: Qoory
nav: Providers
network: true
overview: 'Qoory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Stocks, Web3, and Intelligence.


  Qoory''s developer surface includes documentation, API reference, getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 15.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qoory Domain Security
  slug: qoory-ai-domain-security
  summary_line: TLSv1.3
slug: qoory-ai
tags:
- Company
- Cryptocurrency
- Stocks
- Web3
- Intelligence
website: https://qoory.ai/
---
