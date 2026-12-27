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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server advertised in the Ariglad support documentation llms.txt, letting agents search and read the Ariglad help docs (searchDocumentation, getPage, sendFeedback). It is '
  name: Ariglad Support Docs MCP Server
  slug: ariglad-support-docs-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/ariglad/plans/ariglad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ariglad-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ariglad/conformance/ariglad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ariglad-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ariglad/llms/ariglad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ariglad-llms.txt
- group: agent
  href: https://artifacts.apis.io/ariglad/mcp/ariglad-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ariglad-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ariglad/well-known/ariglad-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ariglad-well-known.yml
- group: other
  href: https://artifacts.apis.io/ariglad/hosts/ariglad-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ariglad-hosts.yml
- group: build
  href: https://artifacts.apis.io/ariglad/integrations/ariglad-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ariglad-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ariglad/vendors/ariglad-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ariglad-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ariglad/security/ariglad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ariglad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ariglad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.ariglad.com/
- group: operate
  title: ''
  type: Support
  url: https://support.ariglad.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.ariglad.com/getting-started/how-ariglad-keeps-your-knowledge-base-up-to-date-automatically
- group: company
  title: ''
  type: Blog
  url: https://ariglad.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ariglad.com/pricing
- group: start
  title: ''
  type: Login
  url: https://ai.ariglad.com/onboard
created: '2026-12-09'
description: 'Ariglad is a Y Combinator-backed company founded in 2023 in Vancouver that automatically maintains support knowledge bases: it reads support tickets, Slack threads and release notes, then drafts new articles, updates stale ones and merges duplicates for a human to approve. It connects to help desks such as Zendesk, Freshdesk, Salesforce, Intercom and Kustomer. Its homepage states that Ariglad is now part of Zendesk, which acquired the team and licensed its technology. Ariglad publishes no public API; its GitBook support docs expose an llms.txt index and a documentation MCP server.'
image: https://cdn.prod.website-files.com/6a6100c3ffb54780d41c57e4/6a83cceb230c77f0499581f6_Untitled%20design%20(53).png
layout: provider
mcp_servers:
- description: Remote MCP server at support.ariglad.com over streamable HTTP; 3 tools listed.
  name: Ariglad Support Docs MCP Server
  slug: ariglad-support-docs-mcp-server
modified: '2026-12-09'
name: Ariglad
nav: Providers
network: true
overview: 'Ariglad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knowledge Base, Customer Service, Artificial Intelligence, and Documentation.


  Ariglad''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Ariglad Plans Pricing
  plan_count: 3
  slug: ariglad-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 24.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.05
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 23.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ariglad Domain Security
  slug: ariglad-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ariglad
tags:
- Company
- Knowledge Base
- Customer Service
- Artificial Intelligence
- Documentation
- Help Desk
website: https://www.ariglad.com/
---
