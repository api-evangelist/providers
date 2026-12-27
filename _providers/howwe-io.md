---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) for reading and updating a Howwe strategy: initiatives, goals, milestones, activities, Strategy Stand-up commitments, users and teams. Authenticated with OAuth 2.1 '
  name: Howwe MCP Server
  slug: howwe-mcp-server
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/howwe-io/well-known/howwe-io-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/howwe-io-help-security.txt
- group: operate
  href: https://artifacts.apis.io/howwe-io/changelog/howwe-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/howwe-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/howwe-io/conventions/howwe-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/howwe-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://www.howwe.io/legal/security
- group: auth
  href: https://artifacts.apis.io/howwe-io/security/howwe-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/howwe-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/howwe-io/authentication/howwe-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/howwe-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/howwe-io/scopes/howwe-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/howwe-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/howwe-io/conformance/howwe-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/howwe-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/howwe-io/llms/howwe-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/howwe-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/howwe-io/mcp/howwe-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/howwe-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/howwe-io/well-known/howwe-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/howwe-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/howwe-io/hosts/howwe-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/howwe-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/howwe-io/integrations/howwe-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/howwe-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/howwe-io/vendors/howwe-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/howwe-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/howwe-io/security/howwe-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howwe-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.howwe.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.howwe.io/mcp
- group: operate
  title: ''
  type: Support
  url: https://help.howwe.io/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.howwe.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.howwe.io/legal/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://help.howwe.io/en/collections/695923-release-notes
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/howwe-technologies/
- group: other
  title: ''
  type: Subprocessors
  url: https://www.howwe.io/legal/subprocessors
- group: other
  title: ''
  type: DataResidency
  url: https://www.howwe.io/compliance
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.howwe.io/legal/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.howwe.io/legal/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.howwe.io/legal/dpa
- group: other
  title: ''
  type: AITransparency
  url: https://www.howwe.io/legal/ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.howwe.io/graphql
  - status: 200
    url: https://howwe.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Howwe (Howwe Technologies AB (publ), Stockholm) makes intelligent strategy execution software for CEOs and management teams, combining software, a method and senior advisory to break strategy into goals, company initiatives, milestones and key activities executed in a weekly rhythm. Its developer surface is the Howwe MCP server, a remote Streamable HTTP endpoint at api.howwe.io secured with OAuth 2.1 through Howwe login, that lets AI assistants such as Copilot, Claude, ChatGPT and Gemini read and update a customer's strategy with the user's own permissions.
image: https://www.howwe.io/og-image.png
layout: provider
mcp_servers:
- description: 'Read and update your Howwe strategy: initiatives, MIGs, milestones, activities and teams.'
  name: Howwe MCP server
  slug: io-howwe-howwe
modified: '2026-12-25'
name: Howwe
nav: Providers
network: true
overview: 'Howwe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Strategy Execution, OKRs, Goal Management, and Performance Management.


  Howwe''s developer surface includes changelog, authentication, documentation, support, and 24 more developer resources.'
plans:
- name: Howwe Plans Pricing
  plan_count: 0
  slug: howwe-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Howwe Rate Limits
  slug: howwe-io-rate-limits
scopes:
- name: Howwe Scopes
  scope_count: 14
  slug: howwe-io-scopes
  summary_line: 14 scopes
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.45
      facet: regulatory
      mean: 15.1
      score: 58.1
      weight: 0.15
    base: 22.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.75
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 85.0
    operational_transparency: 23.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 58.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Howwe Authentication
  slug: howwe-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Howwe Domain Security
  slug: howwe-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Howwe Vulnerability Disclosure
  slug: howwe-io-vulnerability-disclosure
  summary_line: contact published
slug: howwe-io
tags:
- Company
- Strategy Execution
- OKRs
- Goal Management
- Performance Management
- MCP
- Artificial Intelligence
- Software-as-a-Service
website: https://www.howwe.io/
---
