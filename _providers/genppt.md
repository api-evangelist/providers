---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Streamable HTTP MCP server for GenPPT that generates AI presentation decks from prompts, notes, URLs, or renders slides, and exports to PowerPoint, PDF, or images.
  name: GenPPT MCP
  slug: genppt-mcp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/genppt/mcp/genppt-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/genppt-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/genppt/integrations/genppt-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/genppt-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genppt.com/use-cases/developers
- group: auth
  title: ''
  type: Security
  url: https://genppt.com/security
- group: commercial
  href: https://artifacts.apis.io/genppt/plans/genppt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genppt-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/genppt/llms/genppt-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genppt-llms.txt
- group: agent
  href: https://artifacts.apis.io/genppt/mcp/genppt-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genppt-mcp.yml
- group: agent
  href: https://artifacts.apis.io/genppt/well-known/genppt-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genppt-well-known.yml
- group: other
  href: https://artifacts.apis.io/genppt/hosts/genppt-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genppt-hosts.yml
- group: other
  href: https://artifacts.apis.io/genppt/vendors/genppt-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genppt-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genppt.com/blog/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genppt.com/blog/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://genppt.com/examples/sales-deck/saas-first-call
- group: auth
  href: https://artifacts.apis.io/genppt/security/genppt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genppt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genppt.com
- group: company
  title: ''
  type: Blog
  url: https://genppt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://genppt.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://genppt.com/help
- group: docs
  title: ''
  type: Documentation
  url: https://genppt.com/docs/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://genppt.com/docs/mcp
- group: operate
  title: ''
  type: Contact
  url: https://genppt.com
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://genppt.com/mcp
  - status: 200
    url: https://genppt.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: GenPPT is an AI presentation maker that turns prompts, outlines, notes, PDFs or URLs into designed slide decks and social slideshows (LinkedIn and Instagram carousels, X image posts), editable in chat and exportable to native PowerPoint (.pptx), PDF or slide images. Developers and AI agents reach it through a public remote Streamable HTTP MCP server at genppt.com/mcp, authenticated with a Bearer API key, plus a published SKILL.md and MCP server card.
image: https://genppt.com/blog/og-genppt-homepage-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at genppt.com over streamable HTTP requiring an API key; 11 tools listed.
  name: GenPPT MCP Server
  slug: genppt-mcp-server
modified: '2026-12-02'
name: GenPPT
nav: Providers
network: true
overview: 'GenPPT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Automation, Productivity, and Software-as-a-Service.


  GenPPT''s developer surface includes getting-started guide, engineering blog, pricing, support, documentation, API reference, and 15 more developer resources.'
plans:
- name: GenPPT Plans Pricing
  plan_count: 2
  slug: genppt-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genppt/genppt-2026-12-08T211717.png
security:
- kind: domain-security
  name: GenPPT Domain Security
  slug: genppt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: genppt
  slug: genppt-SKILL
  url: https://artifacts.apis.io/genppt/skills/genppt-SKILL.md
slug: genppt
tags:
- Artificial Intelligence
- Presentation
- Automation
- Productivity
- Software-as-a-Service
- Company
website: https://genppt.com
---
