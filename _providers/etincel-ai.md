---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server providing Claude with a trained writing voice.
  name: Étincel MCP
  slug: tincel-mcp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/etincel-ai/authentication/etincel-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/etincel-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/etincel-ai/scopes/etincel-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/etincel-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/etincel-ai/llms/etincel-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/etincel-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/etincel-ai/mcp/etincel-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/etincel-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/etincel-ai/well-known/etincel-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/etincel-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/etincel-ai/hosts/etincel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etincel-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/etincel-ai/vendors/etincel-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/etincel-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/etincel-ai/security/etincel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etincel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://etincel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://etincel.ai/connect
- group: docs
  title: ''
  type: APIReference
  url: https://etincel.ai/api/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://etincel.ai/explore
- group: start
  title: ''
  type: SignUp
  url: https://etincel.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etincel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://etincel.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AIStoryHub
- group: commercial
  href: https://artifacts.apis.io/etincel-ai/terms/etincel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/etincel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/etincel-ai/privacy/etincel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/etincel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/etincel-ai/eligibility/etincel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/etincel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/etincel-ai/ai-preferences/etincel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/etincel-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/etincel-ai/data-license/etincel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/etincel-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: The provider's public documentation does not publish any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec.
  evidence:
  - status: 404
    url: https://etincel.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Étincel is a remote MCP server that gives Claude a trained writing voice. Connect it from Claude Code or Claude Desktop, then ask for an email, a Slack message, a PR review, or a blog post in your voice. Pick a premade tone or train one from your own samples, and audit any draft for AI-writing tells before you publish.
image: https://etincel.ai/opengraph-image
layout: provider
mcp_servers:
- description: ''
  name: Étincel MCP Server
  slug: etincel-ai-mcp-yml
modified: '2026-11-07'
name: Étincel
nav: Providers
network: true
overview: 'Étincel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, MCP, Writing, Voice, and Claude.


  Étincel''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, and 16 more developer resources.'
random_paper: 27
scopes:
- name: Étincel Scopes
  scope_count: 1
  slug: etincel-ai-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 23.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.83
  coverage:
    artifact_dirs: 22
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 36.0
    discoverability: 63.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Étincel Authentication
  slug: etincel-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Étincel Domain Security
  slug: etincel-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: etincel-ai
tags:
- Artificial Intelligence
- MCP
- Writing
- Voice
- Claude
website: https://etincel.ai/
---
