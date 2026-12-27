---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ASR Memory provides an MCP memory server allowing AI tools to store and retrieve memories via a JSON-RPC endpoint. Documentation is at https://asrmemory.com/docs.html.
  name: ASR Memory API
  slug: asr-memory-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/asrmemory-com/authentication/asrmemory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/asrmemory-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/asrmemory-com/conformance/asrmemory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asrmemory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/asrmemory-com/llms/asrmemory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asrmemory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/asrmemory-com/well-known/asrmemory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/asrmemory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/asrmemory-com/hosts/asrmemory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asrmemory-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/asrmemory-com/security/asrmemory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asrmemory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asrmemory.com/
- group: docs
  title: ''
  type: Documentation
  url: https://asrmemory.com/docs.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asrmemory.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asrmemory.com/privacy.html
- group: commercial
  href: https://artifacts.apis.io/asrmemory-com/terms/asrmemory-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asrmemory-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asrmemory-com/privacy/asrmemory-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asrmemory-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/asrmemory-com/ai-preferences/asrmemory-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asrmemory-com-ai-preferences.yml
coverage:
  checked: '2026-11-02'
  detail: Public documentation exists but no machine-readable OpenAPI, GraphQL, AsyncAPI, or other spec is published.
  evidence:
  - status: 200
    url: https://asrmemory.com/docs.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: ASR Memory provides an MCP memory server that lets multiple AI tools share a common memory store. Users can save up to 1,000 memories for free, enabling AI agents to retain context across sessions. The platform offers API keys, a dashboard, and supports tools like Claude, Codex, and Gemini. It emphasizes privacy, with raw content stored and optional summaries for search.
image: https://asrmemory.com/assets/og-image.png
layout: provider
modified: '2026-11-02'
name: ASR Memory
nav: Providers
network: true
overview: 'ASR Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, MCP, Servers, and Collaboration.


  ASR Memory''s developer surface includes authentication, documentation, and 11 more developer resources.'
plans:
- name: ASR Memory Plans Pricing
  plan_count: 0
  slug: asrmemory-com-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: ASR Memory Rate Limits
  slug: asrmemory-com-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 19.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asrmemory-com/asrmemory-com-2026-12-08T193029.png
security:
- kind: authentication
  name: ASR Memory Authentication
  slug: asrmemory-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ASR Memory Domain Security
  slug: asrmemory-com-domain-security
  summary_line: TLSv1.3
slug: asrmemory-com
tags:
- Artificial Intelligence
- Memory
- MCP
- Servers
- Collaboration
website: https://asrmemory.com/
---
