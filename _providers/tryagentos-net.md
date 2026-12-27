---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tryagentos-net/plans/tryagentos-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryagentos-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tryagentos-net/llms/tryagentos-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryagentos-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/tryagentos-net/well-known/tryagentos-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryagentos-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryagentos-net/hosts/tryagentos-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryagentos-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryagentos-net/vendors/tryagentos-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryagentos-net-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tryagentos.net/signin
- group: auth
  href: https://artifacts.apis.io/tryagentos-net/security/tryagentos-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryagentos-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryagentos.net/
- group: docs
  title: ''
  type: Documentation
  url: https://tryagentos.net/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryagentos.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryagentos.net/terms
- group: auth
  title: ''
  type: Security
  url: https://tryagentos.net/security
- group: company
  title: ''
  type: About
  url: https://tryagentos.net/site/about
- group: other
  title: ''
  type: Enterprise
  url: https://tryagentos.net/site/enterprise
- group: other
  title: ''
  type: Insights
  url: https://tryagentos.net/site/insights
- group: other
  title: ''
  type: WhatIs
  url: https://tryagentos.net/site/what-is-agentos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agentosai/
coverage:
  checked: '2026-11-27'
  detail: The provider's docs and API reference pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found after exhaustive probing.
  evidence:
  - status: unreachable
    url: https://api.tryagentos.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: AgentOS is an AI‑powered knowledge‑base platform that connects your email, Slack, Google Workspace tools and meetings into a single, searchable brain. It automatically captures context from Gmail, Slack conversations, Google Drive documents, Calendar events and calls, then lets you query the aggregated information via natural language. Every answer cites its source, and the system integrates with ChatGPT, Claude and Cursor to provide seamless assistance across your workflow.
image: https://tryagentos.net/og-image-v13.png
layout: provider
modified: '2026-11-27'
name: AgentOS
nav: Providers
network: true
overview: 'AgentOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge Base, Integration, and Automation.


  AgentOS''s developer surface includes documentation and 16 more developer resources.'
plans:
- name: AgentOS Plans Pricing
  plan_count: 5
  slug: tryagentos-net-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 19.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.91
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 19.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AgentOS Domain Security
  slug: tryagentos-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryagentos-net
tags:
- Company
- Artificial Intelligence
- Knowledge Base
- Integration
- Automation
website: https://tryagentos.net/
---
