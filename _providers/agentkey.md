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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AgentKey (Data API Layer) Agentic Access
  operation_count: 1
  slug: agentkey-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://agentkey.app
  baseurl_source: spec
  description: The Install API from AgentKey (Data API Layer) — 1 operation(s) for install.
  name: AgentKey (Data API Layer) Install API
  slug: agentkey-install-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/agentkey/agentic-access/agentkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/agentkey-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/agentkey/vocabulary/agentkey-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentkey-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentkey/rules/agentkey-rules.yml
  title: ''
  type: Spectral
  url: rules/agentkey-rules.yml
- group: auth
  href: https://artifacts.apis.io/agentkey/authentication/agentkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentkey-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentkey/conformance/agentkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentkey-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentkey/llms/agentkey-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentkey-llms.txt
- group: other
  href: https://artifacts.apis.io/agentkey/a2a/agentkey-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentkey-a2a.yml
- group: agent
  href: https://artifacts.apis.io/agentkey/well-known/agentkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentkey/hosts/agentkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentkey-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentkey/vendors/agentkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentkey-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentkey/security/agentkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentkey.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentkey.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentkey.app/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentkey.app/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://agentkey.app/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://agentkey.app/blog
- group: operate
  title: ''
  type: Support
  url: https://docs.agentkey.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentkey.app/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentkey.app/privacy.html
- group: commercial
  href: https://artifacts.apis.io/agentkey/terms/agentkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentkey/privacy/agentkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentkey/eligibility/agentkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentkey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentkey/ai-preferences/agentkey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentkey-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentkey.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.agentkey.app/.well-known/skills/index.json
coverage:
  checked: '2026-10-15'
  detail: The provider's documentation does not expose any OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://docs.agentkey.app/api-reference/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-15'
description: AgentKey (Data API Layer) provides a unified gateway that connects AI agents to a wide range of digital services, including social media, crypto, finance, e‑commerce, and more. It offers a single API key to discover, describe, and execute actions across supported agents, with built‑in capabilities like auto‑failover, subscription management, and extensive documentation. The platform aims to simplify integration for developers building intelligent agents that need to interact with diverse external systems.
image: https://agentkey.app/local-assets/site/og-cover-v3.png
layout: provider
modified: '2026-10-15'
name: AgentKey (Data API Layer)
nav: Providers
network: true
overview: 'AgentKey (Data API Layer) is listed with 1 API on the [APIs.io](https://apis.io/) network: Install API. Tagged areas include Company, Data, Integration, Artificial Intelligence, and Automation.


  The AgentKey (Data API Layer) catalog on APIs.io includes 1 Spectral governance ruleset.


  AgentKey (Data API Layer)''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, support, and 19 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: AgentKey (Data API Layer) API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: agentkey-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.84
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 15.6
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/agentkey/agentkey-2026-11-03T120431.png
security:
- kind: authentication
  name: AgentKey (Data API Layer) Authentication
  slug: agentkey-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AgentKey (Data API Layer) Domain Security
  slug: agentkey-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentkey
tags:
- Company
- Data
- Integration
- Artificial Intelligence
- Automation
website: https://agentkey.app/
---
