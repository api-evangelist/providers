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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (Streamable HTTP) for changing a photo background with the user''s Background-Changer.com account: quote prices, list uploads and backdrops, run Clean Cut and optional Blend, check jo'
  name: Background-Changer.com MCP Server
  slug: background-changer-mcp-server
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/background-changer-com/conventions/background-changer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/background-changer-com-conventions.yml
- group: commercial
  href: https://artifacts.apis.io/background-changer-com/plans/background-changer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/background-changer-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/background-changer-com/llms/background-changer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/background-changer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/background-changer-com/well-known/background-changer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/background-changer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/background-changer-com/hosts/background-changer-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/background-changer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/background-changer-com/vendors/background-changer-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/background-changer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/background-changer-com/security/background-changer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/background-changer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://background-changer.com
- group: docs
  title: ''
  type: Documentation
  url: https://background-changer.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://background-changer.com/sign-up
- group: operate
  title: ''
  type: Support
  url: https://background-changer.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://background-changer.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://background-changer.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://background-changer.com/pricing
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://background-changer.com/mcp-server
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://background-changer.com/acceptable-use
- group: other
  title: ''
  type: RefundPolicy
  url: https://background-changer.com/refund-policy
created: '2026-12-13'
description: 'Background-Changer.com is an online photo background changer: it cuts the subject out of a photo and puts it on a colour, gradient, library scene or the user''s own image, then matches colour, edges, light and shadow. The free path runs in the browser; paid Clean Cut (server cut-out) and Blend (AI relight) jobs are billed in credits. Agents reach it through a remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE); no public REST API is published.'
image: https://background-changer.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at background-changer.com over streamable HTTP requiring OAuth; 7 tools listed.
  name: Background-Changer.com MCP server
  slug: background-changer-com-mcp-server
modified: '2026-12-21'
name: Background-Changer.com
nav: Providers
network: true
overview: 'Background-Changer.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Image Editing, Background Removal, Photo Editing, and Artificial Intelligence.


  Background-Changer.com''s developer surface includes documentation, getting-started guide, support, pricing, and 13 more developer resources.'
plans:
- name: Background-Changer.com Plans Pricing
  plan_count: 7
  slug: background-changer-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.69
  coverage:
    artifact_dirs: 10
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.6
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Background-Changer.com Domain Security
  slug: background-changer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: background-changer-com
tags:
- Company
- Image Editing
- Background Removal
- Photo Editing
- Artificial Intelligence
- MCP
website: https://background-changer.com
---
