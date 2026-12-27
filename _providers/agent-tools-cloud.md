---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Discovery and MCP directory API as described in the OpenAPI spec.
  name: Agent Tools Cloud API
  slug: agent-tools-cloud-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/agent-tools-cloud/conformance/agent-tools-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agent-tools-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agent-tools-cloud/llms/agent-tools-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agent-tools-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/agent-tools-cloud/a2a/agent-tools-cloud-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agent-tools-cloud-a2a.yml
- group: other
  href: https://artifacts.apis.io/agent-tools-cloud/hosts/agent-tools-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agent-tools-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-tools-cloud/vendors/agent-tools-cloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agent-tools-cloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agent-tools.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agent-tools.cloud/privacy
- group: start
  title: ''
  type: Login
  url: https://agent-tools.cloud/auth/github/login
- group: docs
  title: ''
  type: APIReference
  url: https://agent-tools.cloud/docs/claim
- group: auth
  href: https://artifacts.apis.io/agent-tools-cloud/security/agent-tools-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-tools-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agent-tools.cloud/
- group: commercial
  href: https://artifacts.apis.io/agent-tools-cloud/terms/agent-tools-cloud-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agent-tools-cloud-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agent-tools-cloud/privacy/agent-tools-cloud-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agent-tools-cloud-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agent-tools-cloud/eligibility/agent-tools-cloud-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agent-tools-cloud-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agent-tools-cloud/ai-preferences/agent-tools-cloud-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agent-tools-cloud-ai-preferences.yml
created: '2026-10-31'
description: Agent Tools provides an open discovery layer for the agent economy, indexing x402 paid APIs, MCP servers, and A2A agents. It aggregates data from sources like Smithery, the official MCP registry, Apify, Agenstry, Prowl, and community lists, offering searchable, safety‑scanned entries. The service is free, requires no signup for read access, and aims to help developers and AI agents find and evaluate callable services safely.
layout: provider
modified: '2026-10-31'
name: Agent Tools
nav: Providers
network: true
overview: 'Agent Tools is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Discovery, Directory, x402, MCP, and A2A.


  Agent Tools'' developer surface includes API reference and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 16.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agent-tools-cloud/agent-tools-cloud-2026-12-08T091540.png
security:
- kind: domain-security
  name: Agent Tools Domain Security
  slug: agent-tools-cloud-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agent-tools-cloud
tags:
- Discovery
- Directory
- x402
- MCP
- A2A
website: https://agent-tools.cloud/
---
