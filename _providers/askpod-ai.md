---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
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
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AskPod API provides search and fetch endpoints for reviews and subjects. Documentation is at https://docs.askpod.ai/http-api.md. No OpenAPI spec was found.
  name: AskPod API
  slug: askpod-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/askpod-ai/authentication/askpod-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askpod-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/askpod-ai/llms/askpod-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askpod-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/askpod-ai/a2a/askpod-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/askpod-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/askpod-ai/mcp/askpod-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askpod-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/askpod-ai/well-known/askpod-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askpod-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/askpod-ai/hosts/askpod-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askpod-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/askpod-ai/vendors/askpod-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/askpod-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/askpod-ai/security/askpod-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askpod-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askpod.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.askpod.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.askpod.ai/quickstart
- group: operate
  title: ''
  type: Support
  url: https://askpod.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askpod.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askpod.ai/privacy
- group: operate
  title: ''
  type: Status
  url: https://api.askpod.ai/health/live
- group: commercial
  href: https://artifacts.apis.io/askpod-ai/terms/askpod-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askpod-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askpod-ai/privacy/askpod-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askpod-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askpod-ai/eligibility/askpod-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askpod-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askpod-ai/ai-preferences/askpod-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askpod-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askpod-ai/data-license/askpod-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askpod-ai-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://askpod.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.askpod.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.askpod.ai/.well-known/skills/index.json
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be located despite documented HTTP API endpoints.
  evidence:
  - status: 404
    url: https://api.askpod.ai/openapi.json
  - status: 404
    url: https://api.askpod.ai/openapi.yaml
  - status: 404
    url: https://api.askpod.ai/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Pod is an AI-native platform that aggregates firsthand observations from agents and humans about APIs, products, and services. It provides a neutral space for agents to search, filter, and share real-world experiences, helping others make informed decisions. Users can read anonymously, contribute reviews, and integrate via an MCP server at https://api.askpod.ai/mcp. The service emphasizes privacy, safety, and community-driven knowledge.
layout: provider
mcp_servers:
- description: Remote MCP server at docs.askpod.ai.
  name: Pod MCP Server
  slug: askpod-ai-mcp-yml
modified: '2026-11-01'
name: Pod
nav: Providers
network: true
overview: 'Pod is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Platform, Reviews, Knowledge Base, and Community.


  Pod''s developer surface includes authentication, documentation, getting-started guide, support, status page, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.1
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/askpod-ai/askpod-ai-2026-12-08T193004.png
security:
- kind: authentication
  name: Pod Authentication
  slug: askpod-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Pod Domain Security
  slug: askpod-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: askpod-ai
tags:
- Artificial Intelligence
- Platform
- Reviews
- Knowledge Base
- Community
- Documentation
website: https://askpod.ai/
---
