---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 42
  human_in_the_loop: 6
  name: PumpGTM Agentic Access
  operation_count: 82
  slug: pumpgtm-com-agentic-access
  summary_line: 82 operations · 42 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Workspaces, connected accounts, sending limits and Energy.
  name: PumpGTM Account API
  slug: pumpgtm-com-account-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Add people straight to a sequence, read and stop leads, and look up X identities.
  name: PumpGTM Leads API
  slug: pumpgtm-com-leads-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Advanced. Approve people one by one before a Play messages them. Most integrations never need this; use POST /plays/{id}/leads instead.
  name: PumpGTM Manual review API
  slug: pumpgtm-com-manual-review-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Run PumpGTM for many clients with one key.
  name: PumpGTM Partner API
  slug: pumpgtm-com-partner-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Find and enrich people, and read buying signals.
  name: PumpGTM People search API
  slug: pumpgtm-com-people-search-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: A Play finds or receives people and messages them with its sequence. Add your own people to any Play with POST /plays/{id}/leads.
  name: PumpGTM Plays API
  slug: pumpgtm-com-plays-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Read replies waiting on you and answer them.
  name: PumpGTM Replies API
  slug: pumpgtm-com-replies-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Pace, funnel and the activity ledger.
  name: PumpGTM Results API
  slug: pumpgtm-com-results-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: The messages a Play or lead list sends, across LinkedIn, email and X.
  name: PumpGTM Sequences API
  slug: pumpgtm-com-sequences-api
- baseURL: https://app.pumpgtm.com/api/v1
  baseurl_source: declared
  description: Signed events for replies, leads and connections.
  name: PumpGTM Webhooks API
  slug: pumpgtm-com-webhooks-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/pumpgtm-com/capabilities/pumpgtm-com-capability-edges.yml
  title: PumpGTM Business Capability Map
  type: CapabilityMap
  url: capabilities/pumpgtm-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pumpgtm-com/agentic-access/pumpgtm-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pumpgtm-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pumpgtm-com/plans/pumpgtm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pumpgtm-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/rules/pumpgtm-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pumpgtm-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/json-ld/pumpgtm-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pumpgtm-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/vocabulary/pumpgtm-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pumpgtm-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pumpgtm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/data-model/pumpgtm-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pumpgtm-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/conventions/pumpgtm-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pumpgtm-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/conventions/pumpgtm-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pumpgtm-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/pumpgtm-com/authentication/pumpgtm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pumpgtm-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/errors/pumpgtm-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pumpgtm-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pumpgtm-com/conformance/pumpgtm-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pumpgtm-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pumpgtm-com/llms/pumpgtm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pumpgtm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pumpgtm-com/mcp/pumpgtm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pumpgtm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pumpgtm-com/well-known/pumpgtm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pumpgtm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pumpgtm-com/hosts/pumpgtm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pumpgtm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pumpgtm-com/vendors/pumpgtm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pumpgtm-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://pumpgtm.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.pumpgtm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.pumpgtm.com/privacy
- group: auth
  href: https://artifacts.apis.io/pumpgtm-com/security/pumpgtm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pumpgtm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pumpgtm.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pumpgtm.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://pumpgtm.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://pumpgtm.com/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://pumpgtm.com/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://pumpgtm.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pumpgtm
- group: commercial
  title: ''
  type: Pricing
  url: https://pumpgtm.com/pricing
created: '2026-11-22'
description: PumpGTM provides an AI‑powered outbound sales platform that helps startups and growth companies find and engage buyers across LinkedIn, X and email. Backed by Y Combinator, it offers self‑serve tools and a done‑for‑you service, with pricing starting at $75 per LinkedIn account per month. The platform includes a Machine‑Control‑Protocol (MCP) server exposing People Data and Signals APIs for integration with AI agents.
image: https://pumpgtm.com/og-pumpgtm.jpg?v=4
jsonld:
- class_count: 1
  name: Pumpgtm Com Context
  property_count: 4
  slug: pumpgtm-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pumpgtm.com.
  name: PumpGTM MCP Server
  slug: pumpgtm-com-mcp-yml
modified: '2026-11-22'
name: PumpGTM
nav: Providers
network: true
overview: 'PumpGTM publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Leads API, Manual review API, and 7 more. Tagged areas include Artificial Intelligence, Sales, Outbound, Startups, and Automation.


  The PumpGTM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PumpGTM''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: PumpGTM Plans Pricing
  plan_count: 2
  slug: pumpgtm-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: PumpGTM API Rules
  rule_count: 67
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 5
  slug: pumpgtm-com-rules
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.17
  coverage:
    artifact_dirs: 24
    catalog_earned: 55.8
    catalog_earned_first_party: 8.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 62.8
    developer_ergonomics: 52.9
    discoverability: 85.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: PumpGTM Authentication
  slug: pumpgtm-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PumpGTM Domain Security
  slug: pumpgtm-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: pumpgtm-com-create-partner-user-and-connect-link
  slug: pumpgtm-com-create-partner-user-and-connect-link
  url: https://artifacts.apis.io/pumpgtm-com/skills/pumpgtm-com-create-partner-user-and-connect-link.md
- name: pumpgtm-com-manage-webhooks
  slug: pumpgtm-com-manage-webhooks
  url: https://artifacts.apis.io/pumpgtm-com/skills/pumpgtm-com-manage-webhooks.md
- name: pumpgtm-com-manual-review
  slug: pumpgtm-com-manual-review
  url: https://artifacts.apis.io/pumpgtm-com/skills/pumpgtm-com-manual-review.md
- name: pumpgtm-com-sequence-create-and-start
  slug: pumpgtm-com-sequence-create-and-start
  url: https://artifacts.apis.io/pumpgtm-com/skills/pumpgtm-com-sequence-create-and-start.md
slug: pumpgtm-com
tags:
- Artificial Intelligence
- Sales
- Outbound
- Startups
- Automation
website: https://pumpgtm.com/
---
