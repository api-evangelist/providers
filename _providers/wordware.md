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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Run deployed WordApps programmatically. Each published WordApp exposes a run endpoint (POST /api/released-app/{app_id}/run) that accepts a JSON body of named inputs (text, image, audio) plus a semanti
  name: Wordware WordApps API
  slug: wordware-wordapps-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/wordware/security/wordware-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wordware-domain-security.yml
- group: build
  href: https://artifacts.apis.io/wordware/packages/wordware-packages.yml
  title: ''
  type: Packages
  url: packages/wordware-packages.yml
- group: agent
  href: https://artifacts.apis.io/wordware/mcp/wordware-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/wordware-mcp.yml
- group: agent
  href: https://artifacts.apis.io/wordware/llms/wordware-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wordware-llms.txt
- group: auth
  href: https://artifacts.apis.io/wordware/authentication/wordware-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wordware-authentication.yml
- group: design
  href: https://artifacts.apis.io/wordware/lifecycle/wordware-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wordware-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wordware/conventions/wordware-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wordware-conventions.yml
- group: design
  href: https://artifacts.apis.io/wordware/conformance/wordware-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wordware-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://wordware.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wordware.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wordware.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wordware.ai/tour
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/6Zm5FGC2kR
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wordware-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wordware.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wordware.ai/privacy
- group: start
  title: ''
  type: Login
  url: https://app.wordware.ai
- group: commercial
  href: https://artifacts.apis.io/wordware/terms/wordware-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wordware-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wordware/privacy/wordware-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wordware-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wordware/eligibility/wordware-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wordware-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wordware/ai-preferences/wordware-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wordware-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wordware/data-license/wordware-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wordware-data-license.yml
created: '2026-07-17'
description: Wordware is a San Francisco AI company (YC S23, backed by Felicis and Spark Capital) that built a web-hosted IDE for building AI agents and LLM applications with natural language "flows". Every flow can be deployed as a standalone WordApp that is simultaneously a web app and a streaming REST API, authenticated with bearer API keys and versioned with a simplified major.minor scheme. In 2026 the company pivoted its flagship product to Sauna, a proactive AI assistant, while the Wordware V1 platform and its WordApps API remain available at app.wordware.ai.
image: https://github.com/wordware-ai.png
layout: provider
mcp_servers:
- description: Wordware operates no official hosted/remote MCP server (no MCP docs page, no entry in the official MCP registry, no MCP repo in the wordware-ai GitHub org). A community-built local stdio server, wordw
  name: Wordware MCP Server
  slug: wordware-mcp
modified: '2026-07-21'
name: Wordware
nav: Providers
network: true
overview: 'Wordware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, AI Agents, LLM, Prompt Engineering, and Workflow Automation.


  Wordware''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 17 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 25.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.19
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 26.2
  provenance:
    conformance: derived
    mcp: third-party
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
screenshot: https://apis.io/screenshots/wordware/wordware-2026-09-02T170931.png
security:
- kind: authentication
  name: Wordware Authentication
  slug: wordware-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wordware Domain Security
  slug: wordware-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wordware
tags:
- Artificial Intelligence
- AI Agents
- LLM
- Prompt Engineering
- Workflow Automation
- No-Code
- Company
website: https://wordware.ai
---
