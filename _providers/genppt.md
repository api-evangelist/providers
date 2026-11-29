---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.2
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Streamable HTTP MCP server for GenPPT that generates AI presentation decks from prompts, notes, URLs, or renders slides, and exports to PowerPoint, PDF, or images.
  name: GenPPT MCP
  slug: genppt-mcp
artifact_total: 4
common:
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
  checked: '2026-11-08'
  detail: No OpenAPI or other machine‑readable contract was found on the provider's domain.
  evidence:
  - status: 404
    url: https://genppt.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: GenPPT provides an AI‑powered presentation maker that transforms outlines, notes, PDFs or URLs into full‑slide decks. Users can edit the generated content in chat, then export to native PowerPoint (.pptx) or PDF. The service includes specialized tools for McKinsey‑style slides, LinkedIn carousel, Instagram carousel, AI pitch decks, and more, with paid plans offering unlimited edits and monthly slide quotas.
image: https://genppt.com/blog/og-genppt-homepage-hero.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at genppt.com requiring an API key.
  name: GenPPT MCP Server
  slug: genppt-mcp-yml
modified: '2026-11-08'
name: GenPPT
nav: Providers
network: true
overview: 'GenPPT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Presentation, Automation, Productivity, and Software-as-a-Service.


  GenPPT''s developer surface includes getting-started guide, engineering blog, pricing, support, documentation, API reference, and 12 more developer resources.'
plans:
- name: GenPPT Plans Pricing
  plan_count: 2
  slug: genppt-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 24.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 35.7
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GenPPT Domain Security
  slug: genppt-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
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
