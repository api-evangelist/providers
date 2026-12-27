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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: greatarrow-ai Agentic Access
  operation_count: 1
  slug: greatarrow-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Multi-tenant AI memory + integrations platform.
  name: GreatArrow AI MCP
  slug: greatarrow-ai-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/greatarrow-ai/agentic-access/greatarrow-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/greatarrow-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/greatarrow-ai/plans/greatarrow-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greatarrow-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/greatarrow-ai/rules/greatarrow-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/greatarrow-ai-rules.yml
- group: build
  href: https://artifacts.apis.io/greatarrow-ai/cli/greatarrow-ai-cli.yml
  title: ''
  type: CLI
  url: cli/greatarrow-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/greatarrow-ai/changelog/greatarrow-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/greatarrow-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/greatarrow-ai/conformance/greatarrow-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greatarrow-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/greatarrow-ai/llms/greatarrow-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greatarrow-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/greatarrow-ai/mcp/greatarrow-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/greatarrow-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/greatarrow-ai/well-known/greatarrow-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatarrow-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/greatarrow-ai/well-known/greatarrow-ai-greatarrow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/greatarrow-ai-greatarrow-security.txt
- group: agent
  href: https://artifacts.apis.io/greatarrow-ai/well-known/greatarrow-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/greatarrow-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/greatarrow-ai/hosts/greatarrow-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greatarrow-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/greatarrow-ai/vendors/greatarrow-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greatarrow-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greatarrow.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.greatarrow.ai/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.greatarrow.ai/status
- group: auth
  title: ''
  type: Security
  url: https://www.greatarrow.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greatarrow.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greatarrow.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.greatarrow.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://www.greatarrow.ai/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.greatarrow.ai/for/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.greatarrow.ai/changelog
- group: auth
  href: https://artifacts.apis.io/greatarrow-ai/security/greatarrow-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/greatarrow-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/greatarrow-ai/security/greatarrow-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greatarrow-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greatarrow.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://greatarrow.ai/openapi.json
  - status: null
    url: https://www.greatarrow.ai/openapi.json
  - status: 401
    url: https://www.greatarrow.ai/api/mcp
  - status: 401
    url: https://www.greatarrow.ai/api/graphql
  - status: 200
    url: https://greatarrow.ai/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: GreatArrow.ai provides an AI‑driven operating system that links Claude, ChatGPT, Cursor and other models to a unified workspace. It stores context, tasks, meetings, contacts and financial data in separate workspaces that can be shared with clients or teams. The platform integrates with tools such as Gmail, Google Calendar, Microsoft 365, Slack, HubSpot and Stripe, allowing business owners, developers, agencies and freelancers to manage their operations from a single interface.
image: https://www.greatarrow.ai/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.greatarrow.ai.
  name: greatarrow-ai MCP Server
  slug: greatarrow-ai-mcp-yml
modified: '2026-11-10'
name: greatarrow-ai
nav: Providers
network: true
overview: 'greatarrow-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Operating System, Workspace, Integration, Developers, and Agencies.


  The greatarrow-ai catalog on APIs.io includes 1 Spectral governance ruleset.


  greatarrow-ai''s developer surface includes CLI, changelog, support, pricing, documentation, API reference, and 20 more developer resources.'
plans:
- name: greatarrow-ai Plans Pricing
  plan_count: 3
  slug: greatarrow-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: greatarrow-ai API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: greatarrow-ai-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 35.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.41
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 85.0
    operational_transparency: 38.1
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greatarrow-ai/greatarrow-ai-2026-12-08T213203.png
security:
- kind: domain-security
  name: greatarrow-ai Domain Security
  slug: greatarrow-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: greatarrow-ai Vulnerability Disclosure
  slug: greatarrow-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: greatarrow-ai
tags:
- AI Operating System
- Workspace
- Integration
- Developers
- Agencies
- Freelancers
- Enterprise
website: https://greatarrow.ai/
---
