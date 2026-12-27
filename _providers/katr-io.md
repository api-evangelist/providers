---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server that lets AI assistants query KATR's catalog of free AI and tech deals, including cloud and API credits, startup, open source and student offers, checked three times a day.
  name: Bons plans IA gratuits (KATR) MCP Server
  slug: bons-plans-ia-gratuits-mcp
- description: Public read-only JSON feed ("Flux JSON") of KATR's current free AI and tech offers (name, url, description, updated_at, count and an offers[] list with slug, provider, audience, type, value, eligibili
  name: Bons plans IA gratuits (KATR) JSON Feed
  slug: bons-plans-ia-gratuits-json-feed
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/katr-io/rate-limits/katr-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/katr-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/katr-io/plans/katr-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/katr-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/katr-io/conventions/katr-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/katr-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/katr-io/lifecycle/katr-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/katr-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/katr-io/conformance/katr-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/katr-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/katr-io/llms/katr-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/katr-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/katr-io/mcp/katr-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/katr-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/katr-io/hosts/katr-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/katr-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/katr-io/vendors/katr-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/katr-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/katr-io/security/katr-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/katr-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://katr.io/
- group: company
  title: ''
  type: Blog
  url: https://katr.io/labo
- group: operate
  title: ''
  type: Support
  url: https://katr.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://katr.io/cgv
- group: commercial
  title: ''
  type: LegalNotice
  url: https://katr.io/mentions-legales
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://katr.io/confidentialite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/katrieme
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/katr-io/
created: '2026-12-25'
description: KATR is a French AI agency, operated by Kenza Aubry as a sole proprietorship (entrepreneure individuelle, SIREN 923 184 691). It designs custom AI agents and systems that work inside a company's existing tools, such as e-mail, CRM, quotes and payment reminders, and it also offers AI audits, training and sector-specific agents. KATR publishes "Bons plans IA gratuits", a catalog of free AI and tech deals (cloud and API credits, startup, open source and student offers) that is checked three times a day. The catalog is also exposed to AI assistants as a remote Model Context Protocol (MCP) server at katr.io/mcp, listed in the official MCP registry as io.katr/bons-plans.
examples:
- key_count: 6
  name: KATR Bons Plans Offres Feed
  slug: katr-io-bons-plans-offres-feed
- key_count: 3
  name: KATR Mcp Initialize
  slug: katr-io-mcp-initialize
- key_count: 3
  name: KATR Mcp Tools List
  slug: katr-io-mcp-tools-list
image: https://katr.io/assets/katr-og.png
layout: provider
mcp_servers:
- description: Free, public, read-only remote MCP server (Streamable HTTP, no account, no key) exposing KATR's catalog of current free AI and tech deals. Listed in the official MCP registry as io.katr/bons-plans. Co
  name: Bons plans IA gratuits (KATR) MCP Server
  slug: bons-plans-ia-gratuits-katr-mcp-server
modified: '2026-12-25'
name: KATR
nav: Providers
network: true
overview: 'KATR is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and Deals.


  KATR''s developer surface includes engineering blog, support, and 16 more developer resources.'
plans:
- name: KATR Plans Pricing
  plan_count: 1
  slug: katr-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: KATR Rate Limits
  slug: katr-io-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.52
  coverage:
    artifact_dirs: 17
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 7.8
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: KATR Authentication
  slug: katr-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: KATR Domain Security
  slug: katr-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: katr-io
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- Deals
- Automation
- France
website: https://katr.io/
---
