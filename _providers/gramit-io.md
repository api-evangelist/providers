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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 30.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets AI assistants draw new diagrams, build data models, explain concepts visually, make hand-drawn sketches, change existing boards and read boards in a Gram
  name: Gramit MCP Server
  slug: gramit-mcp-server
- description: The published diagram language behind every Gramit board, documented for AI assistants as plain text with a full language reference, a JSON Schema for validating a document, an icon id search returnin
  name: Gramit Code (Gramit YAML)
  slug: gramit-code
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/gramit-io/rate-limits/gramit-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gramit-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gramit-io/plans/gramit-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gramit-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gramit-io/components/gramit-io-components.yml
  title: ''
  type: Components
  url: components/gramit-io-components.yml
- group: design
  href: https://artifacts.apis.io/gramit-io/conventions/gramit-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gramit-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gramit-io/security/gramit-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gramit-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gramit-io/authentication/gramit-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gramit-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gramit-io/scopes/gramit-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gramit-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/gramit-io/llms/gramit-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gramit-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/gramit-io/well-known/gramit-io-gramit-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gramit-io-gramit-security.txt
- group: agent
  href: https://artifacts.apis.io/gramit-io/well-known/gramit-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gramit-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gramit-io/hosts/gramit-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gramit-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gramit-io/integrations/gramit-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gramit-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gramit-io/vendors/gramit-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gramit-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gramit-io/security/gramit-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gramit-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gramit-io/security/gramit-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gramit-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gramit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gramit.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gramit.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.gramit.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gramit.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gramit.io/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.gramit.io/trust
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.gramit.io/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.gramit.io/content-safety
created: '2026-12-25'
description: 'Gramit is a free, browser-based hierarchical diagram editor and whiteboard from Brazil whose defining feature is nested subflows: any node can open into its own diagram. Boards read and write Gramit Code (Gramit YAML), a published diagram language with a JSON Schema so humans and AI assistants can author boards as code, and a remote MCP server at mcp.gramit.io lets Claude, ChatGPT, Cursor and other assistants create, read and change boards in a user''s account after OAuth sign-in. Free, Pro and Team plans are offered; boards saved to an account are encrypted on the device.'
image: https://www.gramit.io/favicon.ico
json_schemas:
- name: Gramit document
  property_count: 2
  slug: gramit-io-document
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gramit.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: Gramit MCP server
  slug: gramit-mcp-server
modified: '2026-12-25'
name: Gramit
nav: Providers
network: true
overview: 'Gramit is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagramming, Whiteboard, MCP, and Artificial Intelligence.


  Gramit''s developer surface includes authentication, documentation, pricing, support, and 20 more developer resources.'
plans:
- name: Gramit Plans Pricing
  plan_count: 3
  slug: gramit-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Gramit Rate Limits
  slug: gramit-io-rate-limits
scopes:
- name: Gramit Scopes
  scope_count: 1
  slug: gramit-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.38
      facet: regulatory
      mean: 15.1
      score: 44.3
      weight: 0.15
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.72
  coverage:
    artifact_dirs: 15
    catalog_earned: 66.0
    catalog_earned_first_party: 20.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 22.1
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gramit Authentication
  slug: gramit-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gramit Domain Security
  slug: gramit-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gramit Vulnerability Disclosure
  slug: gramit-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gramit-io
tags:
- Company
- Diagramming
- Whiteboard
- MCP
- Artificial Intelligence
- Data Modeling
- Collaboration
- YAML
website: https://gramit.io/
---
