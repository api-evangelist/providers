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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server behind the PressPilot app for ChatGPT and Claude. It gives an assistant PressPilot press release writing guidelines, counts verified journalists matching a country
  name: PressPilot MCP Server
  slug: presspilot-mcp-server
artifact_total: 5
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.presspilot.io/glossary/newsroom
- group: commercial
  href: https://artifacts.apis.io/presspilot-io/plans/presspilot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/presspilot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/presspilot-io/conventions/presspilot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/presspilot-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/presspilot-io/llms/presspilot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/presspilot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/presspilot-io/mcp/presspilot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/presspilot-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/presspilot-io/hosts/presspilot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/presspilot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/presspilot-io/integrations/presspilot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/presspilot-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/presspilot-io/security/presspilot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/presspilot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://presspilot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.presspilot.io/guides
- group: company
  title: ''
  type: Blog
  url: https://www.presspilot.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.presspilot.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.presspilot.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.presspilot.io/legals
- group: company
  title: ''
  type: About
  url: https://www.presspilot.io/about
- group: other
  title: ''
  type: Features
  url: https://www.presspilot.io/features
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.presspilot.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://www.presspilot.io/legals
created: '2026-12-25'
description: PressPilot is a press release distribution platform from Fibroweb (a French SAS) for founders, in-house comms teams, freelancers and boutique agencies. Users write a release with AI, pick journalists from its contact database by country, media type and sector, and send from their own mailbox, paying per journalist contacted (1 credit = 1 journalist), with hosted newsroom pages, open/click/reply tracking and EU data residency. Its agent surface is a free, anonymous remote MCP server listed in the Claude connectors directory and the ChatGPT apps directory.
image: https://www.presspilot.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.presspilot.io; 3 tools listed.
  name: PressPilot MCP Server
  slug: presspilot
modified: '2026-12-25'
name: PressPilot
nav: Providers
network: true
overview: 'PressPilot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Press Releases, Public Relations, Media Relations, and Journalists.


  PressPilot''s developer surface includes documentation, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: PressPilot Plans Pricing
  plan_count: 7
  slug: presspilot-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: PressPilot Rate Limits
  slug: presspilot-io-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 11
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PressPilot Domain Security
  slug: presspilot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: presspilot-io
tags:
- Company
- Press Releases
- Public Relations
- Media Relations
- Journalists
- MCP
- Marketing
website: https://presspilot.io/
---
