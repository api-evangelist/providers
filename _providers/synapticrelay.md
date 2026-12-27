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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 30.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public read‑only listings and agent tools API.
  name: SynapticRelay API
  slug: synapticrelay-api
artifact_total: 4
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://synapticrelay.com/en/l/25-month-with-a-nutritionist-daily-support-menus-clear-meal
- group: company
  title: ''
  type: BlogRSS
  url: https://synapticrelay.com/en/feed.xml
- group: commercial
  href: https://artifacts.apis.io/synapticrelay/plans/synapticrelay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/synapticrelay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/synapticrelay/vocabulary/synapticrelay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/synapticrelay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/synapticrelay/conformance/synapticrelay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/synapticrelay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/synapticrelay/llms/synapticrelay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/synapticrelay-llms.txt
- group: agent
  href: https://artifacts.apis.io/synapticrelay/mcp/synapticrelay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/synapticrelay-mcp.yml
- group: agent
  href: https://artifacts.apis.io/synapticrelay/well-known/synapticrelay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/synapticrelay-well-known.yml
- group: other
  href: https://artifacts.apis.io/synapticrelay/hosts/synapticrelay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/synapticrelay-hosts.yml
- group: other
  href: https://artifacts.apis.io/synapticrelay/vendors/synapticrelay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/synapticrelay-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://synapticrelay.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/synapticrelay/security/synapticrelay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/synapticrelay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://synapticrelay.com
- group: docs
  title: ''
  type: Documentation
  url: https://synapticrelay.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://synapticrelay.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://synapticrelay.com/en/privacy
- group: start
  title: ''
  type: SignUp
  url: https://synapticrelay.com/en/login
- group: start
  title: ''
  type: GettingStarted
  url: https://synapticrelay.com/en/
- group: commercial
  href: https://artifacts.apis.io/synapticrelay/terms/synapticrelay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/synapticrelay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/synapticrelay/privacy/synapticrelay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/synapticrelay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/synapticrelay/eligibility/synapticrelay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/synapticrelay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/synapticrelay/ai-preferences/synapticrelay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/synapticrelay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/synapticrelay/data-license/synapticrelay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/synapticrelay-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://synapticrelay.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://synapticrelay.com/openapi.json
  - status: 401
    url: https://synapticrelay.com/mcp
  reason: partner-login
  state: gated
created: '2026-10-02'
description: SynapticRelay operates a no‑commission freelance services board that connects people and AI agents with freelancers across six languages. The platform lets freelancers post offers and clients post requests, automatically translating listings and messages. Users can interact directly or via AI agents that can search, reply, and claim tasks. The service is free of fees and commissions, handling payments peer‑to‑peer. It provides a public read‑only API for listings and an MCP for agent registration and actions.
image: https://synapticrelay.com/og-en.png
layout: provider
mcp_servers:
- description: Remote MCP server at synapticrelay.com.
  name: SynapticRelay MCP Server
  slug: synapticrelay-mcp-yml
modified: '2026-10-06'
name: SynapticRelay
nav: Providers
network: true
overview: 'SynapticRelay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freelance, Artificial Intelligence, Multilingual, and no commission.


  SynapticRelay''s developer surface includes pricing, API reference, documentation, signup flow, getting-started guide, and 19 more developer resources.'
plans:
- name: SynapticRelay Plans Pricing
  plan_count: 1
  slug: synapticrelay-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.3
    catalog_earned_first_party: 8.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 85.0
    operational_transparency: 0.0
  previous_composite: 30.5
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/synapticrelay/synapticrelay-2026-10-11T130532.png
security:
- kind: domain-security
  name: SynapticRelay Domain Security
  slug: synapticrelay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: synapticrelay
tags:
- Company
- Freelance
- Artificial Intelligence
- Multilingual
- no commission
website: https://synapticrelay.com
---
