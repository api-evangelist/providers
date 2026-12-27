---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/index/security/index-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/index-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alloy.app
- group: docs
  title: ''
  type: Documentation
  url: https://alloy.app/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://alloy.app/guide
- group: commercial
  title: ''
  type: Pricing
  url: https://alloy.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alloy.app/planning/start
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alloy.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alloy.app/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://alloy.app/blog
- group: operate
  title: ''
  type: Support
  url: https://alloy.app/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://indexstatus.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://alloy.app/launches
- group: design
  href: https://artifacts.apis.io/index/lifecycle/index-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/index-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/index/mcp/index-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/index-mcp.yml
- group: agent
  href: https://artifacts.apis.io/index/llms/index-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/index-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://alloy.app/security
- group: auth
  href: https://artifacts.apis.io/index/security/index-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/index-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/index/security/index-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/index-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://alloy.app/security
- group: other
  href: https://artifacts.apis.io/index/privacy/index-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/index-privacy-policy.yml
created: '2026-07-17'
description: Index is the company behind Alloy (alloy.app), an AI-native product-planning and prototyping platform that lets product managers turn any live web app into a pixel-perfect, editable prototype in seconds and ship experiments on real data instead of static mock-ups. Founded by Simon Kubica (ex-Atlassian) and Christian Iacullo (ex-Canva), the company was originally launched as "Index" at index.inc and has since rebranded the product to Alloy. It unifies customer feedback, engineering execution (deep Linear and Jira integration), and design mocks into one workspace of whiteboards, tables, boards, and roadmaps, and exposes an Alloy MCP server so assistants like Claude and Codex can read session design, chat, and code context to accelerate developer handoff. Index is a seed-stage company backed by Bain Capital Ventures. This profile was added to the API Evangelist network as a portfolio-lead stub and enriched from public developer and security surfaces.
image: https://alloy.app/static/nextjs-alloy/_next/static/media/og-cover.698c36ae.png
layout: provider
mcp_servers:
- description: Alloy MCP lets AI assistants like Claude and Codex securely read Alloy session context - the design, chat, and code context behind prototyping work - to accelerate developer handoff, implement prototy
  name: Index MCP Server
  slug: alloy
modified: '2026-07-19'
name: Index
nav: Providers
network: true
overview: 'Index is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Product Management, Product-Planning, and Prototyping.


  Index''s developer surface includes documentation, getting-started guide, pricing, signup flow, engineering blog, support, changelog, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 25.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 23.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.3
    operational_transparency: 42.9
  previous_composite: 25.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/index/index-2026-07-25T222256.png
security:
- kind: domain-security
  name: Index Domain Security
  slug: index-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Index Vulnerability Disclosure
  slug: index-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Index Trust Center
  slug: index-trust-center
  summary_line: SOC 2 Type II
slug: index
tags:
- Company
- Ai Apps
- Product Management
- Product-Planning
- Prototyping
- Roadmapping
- Customer Feedback
- Developer Tools
- MCP
- Linear
website: https://alloy.app
---
