---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    mcp_registry_listing: hosted
    mcp_server: verified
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol connector (streamable HTTP) that lets an AI assistant signed in to a user's Split the Tab account split a receipt into claimable items, claim and release items, check a b
  name: Split the Tab MCP Connector
  slug: split-the-tab-mcp-connector
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/splitthetab-ai/mcp/splitthetab-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/splitthetab-ai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/splitthetab-ai/plans/splitthetab-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/splitthetab-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/splitthetab-ai/conventions/splitthetab-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/splitthetab-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/splitthetab-ai/authentication/splitthetab-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/splitthetab-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/splitthetab-ai/scopes/splitthetab-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/splitthetab-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/splitthetab-ai/conformance/splitthetab-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/splitthetab-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/splitthetab-ai/llms/splitthetab-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/splitthetab-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/splitthetab-ai/well-known/splitthetab-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/splitthetab-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/splitthetab-ai/hosts/splitthetab-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/splitthetab-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/splitthetab-ai/integrations/splitthetab-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/splitthetab-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/splitthetab-ai/vendors/splitthetab-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/splitthetab-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/splitthetab-ai/security/splitthetab-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/splitthetab-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://splitthetab.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://splitthetab.ai/assistants
- group: start
  title: ''
  type: GettingStarted
  url: https://splitthetab.ai/how-it-works
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://splitthetab.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://splitthetab.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://splitthetab.ai/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://splitthetab.ai/privacy
created: '2026-12-24'
description: Split the Tab is a free web app, run by The Rares Collectors (Wyoming, USA), that splits an itemized restaurant bill by receipt item. A host uploads a receipt photo or PDF that AI extracts into line items, shares one unlisted link, and friends claim what they had without an account; tax, tip and fees are spread proportionally and guests settle with the host through Venmo or Zelle. It publishes a remote, OAuth-protected MCP connector so AI assistants such as Claude, ChatGPT, Grok and Meta Muse can split receipts, claim items and track who has paid on a signed-in user's behalf.
image: https://splitthetab.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP connector that lets an AI assistant (Claude, ChatGPT, Grok, Grok Bot, Meta Muse) split an itemized receipt into claimable items, claim and release items, check a bill's standing and each pe
  name: Split the Tab MCP connector
  slug: ai-splitthetab-split-the-tab-account
modified: '2026-12-24'
name: Split the Tab
nav: Providers
network: true
overview: 'Split the Tab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Bill Splitting, Payments, Receipts, and Consumer.


  Split the Tab''s developer surface includes authentication, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Split the Tab Plans Pricing
  plan_count: 1
  slug: splitthetab-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Split the Tab Rate Limits
  slug: splitthetab-ai-rate-limits
scopes:
- name: Split the Tab Scopes
  scope_count: 2
  slug: splitthetab-ai-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 25.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 19.5
      score: 34.4
      weight: 0.15
    base: 23.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.24
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Split the Tab Authentication
  slug: splitthetab-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Split the Tab Domain Security
  slug: splitthetab-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: splitthetab-ai
tags:
- Company
- Bill Splitting
- Payments
- Receipts
- Consumer
- MCP
- AI Assistant
- Restaurant
website: https://splitthetab.ai/
---
