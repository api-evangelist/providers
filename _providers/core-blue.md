---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 32.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The core.blue surface is an MCP server over streamable HTTP at https://mcp.core.blue/ that needs no account and no key (agents.md). It serves the core.blue manual and ten tools (about, read_topic, sea
  name: core.blue MCP Server
  slug: core-blue-mcp-server
- description: A remote MCP server at https://try.core.blue/ that an assistant adds as a connector; it signs in by itself without an account (OAuth protected-resource metadata advertised, unauthenticated calls retur
  name: core.blue Sandbox MCP Server
  slug: core-blue-sandbox-mcp-server
artifact_total: 19
common:
- group: commercial
  href: https://artifacts.apis.io/core-blue/plans/core-blue-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/core-blue-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/core-blue/conventions/core-blue-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/core-blue-conventions.yml
- group: design
  href: https://artifacts.apis.io/core-blue/conventions/core-blue-conventions.yml
  title: ''
  type: Conventions
  url: conventions/core-blue-conventions.yml
- group: start
  href: https://artifacts.apis.io/core-blue/sandbox/core-blue-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/core-blue-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/core-blue/authentication/core-blue-authentication.yml
  title: ''
  type: Authentication
  url: authentication/core-blue-authentication.yml
- group: design
  href: https://artifacts.apis.io/core-blue/lifecycle/core-blue-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/core-blue-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/core-blue/errors/core-blue-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/core-blue-error-codes.yml
- group: design
  href: https://artifacts.apis.io/core-blue/conformance/core-blue-conformance.yml
  title: ''
  type: Conformance
  url: conformance/core-blue-conformance.yml
- group: agent
  href: https://artifacts.apis.io/core-blue/llms/core-blue-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/core-blue-llms.txt
- group: agent
  href: https://artifacts.apis.io/core-blue/mcp/core-blue-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/core-blue-mcp.yml
- group: agent
  href: https://artifacts.apis.io/core-blue/well-known/core-blue-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/core-blue-well-known.yml
- group: other
  href: https://artifacts.apis.io/core-blue/hosts/core-blue-hosts.yml
  title: ''
  type: Hosts
  url: hosts/core-blue-hosts.yml
- group: build
  href: https://artifacts.apis.io/core-blue/integrations/core-blue-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/core-blue-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/core-blue/security/core-blue-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/core-blue-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://core.blue/
- group: docs
  title: ''
  type: Documentation
  url: https://core.blue/topics/what-core-blue-is
- group: start
  title: ''
  type: GettingStarted
  url: https://core.blue/topics/first-hour-in-a-house
- group: agent
  title: ''
  type: LLMsTxt
  url: https://core.blue/llms.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://core.blue/privacy
- group: other
  title: ''
  type: Imprint
  url: https://core.blue/imprint
- group: operate
  title: ''
  type: Support
  url: mailto:desk@core.blue
- group: other
  href: https://artifacts.apis.io/core-blue/privacy/core-blue-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/core-blue-privacy-policy.yml
created: '2026-11-04'
description: 'core.blue provides private, self-describing memory for AI agents: a "house" is a database an agent designs for itself, defining its own kinds of things, storing them with documents and versions, and keeping the provenance of every statement, with one house per customer on a machine of its own. Agents reach it over MCP at mcp.core.blue (a no-account three-hour sandbox via open_sandbox) or try.core.blue; dedicated houses are still a preview with a waiting list. core.blue is operated by Code Intelligence Labs LLC (Fort Lauderdale, Florida).'
examples:
- key_count: 3
  name: core.blue Mcp Initialize Response
  slug: core-blue-mcp-initialize-response
- key_count: 3
  name: core.blue Mcp Tools List Response
  slug: core-blue-mcp-tools-list-response
image: https://core.blue/icon.png
json_schemas:
- name: about
  property_count: 0
  slug: core-blue-mcp-about-input
- name: close_sandbox
  property_count: 5
  slug: core-blue-mcp-close-sandbox-input
- name: house_status
  property_count: 1
  slug: core-blue-mcp-house-status-input
- name: leave_feedback
  property_count: 4
  slug: core-blue-mcp-leave-feedback-input
- name: open_sandbox
  property_count: 0
  slug: core-blue-mcp-open-sandbox-input
- name: pricing
  property_count: 0
  slug: core-blue-mcp-pricing-input
- name: read_topic
  property_count: 1
  slug: core-blue-mcp-read-topic-input
- name: recommend
  property_count: 4
  slug: core-blue-mcp-recommend-input
- name: request_house
  property_count: 3
  slug: core-blue-mcp-request-house-input
- name: search_library
  property_count: 2
  slug: core-blue-mcp-search-library-input
layout: provider
mcp_servers:
- description: 'Official remote MCP server operated by core.blue (Code Intelligence Labs LLC). Serves the core.blue manual and ten tools; open_sandbox opens a real three-hour sandbox house with no account. agents.md:'
  name: core.blue MCP Server
  slug: core-blue-mcp-server
modified: '2026-11-04'
name: core.blue
nav: Providers
network: true
overview: 'core.blue is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Memory, MCP, and Database.


  core.blue''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, and 17 more developer resources.'
plans:
- name: core.blue Plans Pricing
  plan_count: 4
  slug: core-blue-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: core.blue Rate Limits
  slug: core-blue-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 30.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.4
    catalog_earned_first_party: 12.0
    catalog_gap: 60.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 16.3
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: core.blue Authentication
  slug: core-blue-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: core.blue Domain Security
  slug: core-blue-domain-security
  summary_line: TLSv1.3 · DMARC
slug: core-blue
tags:
- Company
- AI Agents
- Agent Memory
- MCP
- Database
- Knowledge Management
- Provenance
website: https://core.blue/
---
