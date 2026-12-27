---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) for Taskthread, the task board shared by a person and their AI assistants. Connected assistants list and create boards (flows) and tasks, claim a task under '
  name: Taskthread MCP Server
  slug: taskthread-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/denegra-ai/plans/denegra-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/denegra-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/denegra-ai/changelog/denegra-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/denegra-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/denegra-ai/conventions/denegra-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/denegra-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/denegra-ai/authentication/denegra-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/denegra-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/denegra-ai/scopes/denegra-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/denegra-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/denegra-ai/lifecycle/denegra-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/denegra-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/denegra-ai/conformance/denegra-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/denegra-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/denegra-ai/llms/denegra-ai-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/denegra-ai-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/denegra-ai/llms/denegra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/denegra-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/denegra-ai/well-known/denegra-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/denegra-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/denegra-ai/well-known/denegra-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/denegra-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/denegra-ai/hosts/denegra-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/denegra-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/denegra-ai/integrations/denegra-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/denegra-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/denegra-ai/vendors/denegra-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/denegra-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/denegra-ai/security/denegra-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/denegra-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/denegra-ai/security/denegra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/denegra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://denegra.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/denegra-ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://denegra.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://denegra.ai/security
- group: operate
  title: ''
  type: Support
  url: https://denegra.ai/support
- group: company
  title: ''
  type: Blog
  url: https://taskthread.denegra.ai/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taskthread.denegra.ai/terms.html
- group: commercial
  title: ''
  type: Pricing
  url: https://taskthread.denegra.ai/lifetime/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://taskthread.denegra.ai/privacy.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://taskthread.denegra.ai/mcp
  - status: 200
    url: https://denegra.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Denegra (Denegra L.L.C-FZ, Meydan Free Zone, Dubai) builds Denegra AI Mesh, a sovereign AI platform for regulated industries, and the products on it: Hayat, a healthcare engagement companion reached by app, calls, WhatsApp and Telegram; Denegra Derbent, a secure AI gateway that masks personal data before requests reach a model; and Taskthread (formerly Taskflow), a task board shared by people and AI assistants. Taskthread exposes a hosted remote MCP server secured with OAuth 2.1 and dynamic client registration, so Claude, ChatGPT, Codex, Cursor and other MCP clients can list, create, claim, hand off and complete tasks. Denegra was added to the catalog from its Taskthread listing in the MCP Registry.'
image: https://denegra.ai/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at taskthread.denegra.ai over streamable HTTP requiring OAuth; 31 tools listed.
  name: Denegra MCP Server
  slug: ai-denegra-taskthread-taskthread
modified: '2026-12-24'
name: Denegra
nav: Providers
network: true
overview: 'Denegra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Task Management, and Productivity.


  Denegra''s developer surface includes changelog, authentication, support, engineering blog, pricing, and 20 more developer resources.'
plans:
- name: Denegra Plans Pricing
  plan_count: 3
  slug: denegra-ai-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Denegra Rate Limits
  slug: denegra-ai-rate-limits
scopes:
- name: Denegra Scopes
  scope_count: 3
  slug: denegra-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.32
      facet: regulatory
      mean: 12.1
      score: 34.2
      weight: 0.15
    base: 32.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Denegra Authentication
  slug: denegra-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Denegra Domain Security
  slug: denegra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Denegra Vulnerability Disclosure
  slug: denegra-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: denegra-ai
tags:
- Company
- Artificial Intelligence
- MCP
- Task Management
- Productivity
- AI Agents
- Healthcare
- Sovereign AI
website: https://denegra.ai/
---
