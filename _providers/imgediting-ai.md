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
  - scopes
  - security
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets an AI assistant list the product photos a user uploaded to the Img Editing studio, edit up to ten of them with one instruction or recipe, upscale finished p
  name: Img Editing MCP Server
  slug: img-editing-mcp-server
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/imgediting-ai/authentication/imgediting-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imgediting-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/imgediting-ai/scopes/imgediting-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/imgediting-ai-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/imgediting-ai/plans/imgediting-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imgediting-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imgediting-ai/conformance/imgediting-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imgediting-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imgediting-ai/llms/imgediting-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imgediting-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/imgediting-ai/mcp/imgediting-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imgediting-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imgediting-ai/well-known/imgediting-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imgediting-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/imgediting-ai/hosts/imgediting-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/imgediting-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/imgediting-ai/vendors/imgediting-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/imgediting-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imgediting.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://imgediting.ai/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imgediting.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://imgediting.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://imgediting.ai/blog
- group: auth
  href: https://artifacts.apis.io/imgediting-ai/security/imgediting-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imgediting-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imgediting.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://imgediting.ai/guides
- group: docs
  title: ''
  type: Documentation
  url: https://imgediting.ai/mcp-server
created: '2026-12-13'
description: Img Editing provides AI-powered product photo editing via a Multi-Channel Processor (MCP) server. Users can submit a single instruction to edit sets of product images across a catalogue, applying consistent lighting, background, and style, then export the results in marketplace‑ready sizes. The service targets online sellers and brands looking to automate visual content creation at scale.
image: https://imgediting.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at imgediting.ai requiring OAuth; 7 tools listed.
  name: Img Editing MCP server
  slug: img-editing-mcp-server
modified: '2026-12-21'
name: Img Editing
nav: Providers
network: true
overview: 'Img Editing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Editing, Product Photos, Automation, and E-Commerce.


  Img Editing''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Img Editing Plans Pricing
  plan_count: 13
  slug: imgediting-ai-plans-pricing
random_paper: 24
scopes:
- name: Img Editing Scopes
  scope_count: 4
  slug: imgediting-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 27.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Img Editing Authentication
  slug: imgediting-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Img Editing Domain Security
  slug: imgediting-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imgediting-ai
tags:
- Artificial Intelligence
- Image Editing
- Product Photos
- Automation
- E-Commerce
website: https://imgediting.ai
---
