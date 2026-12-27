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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP App server that opens the Perspecto mockup editor inside a chat. Its make_mockup tool takes optional look, device, angle, shape and background settings and returns an interactive UI resourc
  name: Perspecto MCP Server
  slug: perspecto-mcp-server
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/perspecto-io/plans/perspecto-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/perspecto-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/perspecto-io/changelog/perspecto-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/perspecto-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/perspecto-io/conventions/perspecto-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/perspecto-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/perspecto-io/llms/perspecto-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perspecto-io-llms.txt
- group: other
  href: https://artifacts.apis.io/perspecto-io/hosts/perspecto-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/perspecto-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/perspecto-io/integrations/perspecto-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/perspecto-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/perspecto-io/vendors/perspecto-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/perspecto-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/perspecto-io/security/perspecto-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perspecto-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perspecto.io/
- group: docs
  title: ''
  type: Documentation
  url: https://perspecto.io/guides
- group: operate
  title: ''
  type: Support
  url: https://perspecto.io/help
- group: company
  title: ''
  type: Blog
  url: https://perspecto.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://perspecto.io/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://perspecto.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://perspecto.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perspecto.io/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://perspecto.io/llms.txt
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://perspecto.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://perspecto.io/privacy
created: '2026-12-25'
description: 'Perspecto is a browser tool by independent maker Daniel Petrevski that turns a flat screenshot, design, logo or line of text into a 3D image: tilted, curved, bent or wrapped, or placed inside a 3D iPhone, Pixel, Galaxy, iPad, MacBook, iMac, Studio Display or curved monitor. Rendering happens on the user''s device and nothing is uploaded. It ships a free, no-sign-in remote MCP server (an MCP App) at perspecto.io/mcp that opens the Perspecto mockup editor inside Claude and other MCP App clients. Not the Perspecto puzzle or board game.'
image: https://perspecto.io/og-image.jpg?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at perspecto.io; 1 tool listed.
  name: Perspecto MCP server
  slug: perspecto
modified: '2026-12-25'
name: Perspecto
nav: Providers
network: true
overview: 'Perspecto is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mockups, Design Tools, 3D, and Screenshots.


  Perspecto''s developer surface includes changelog, documentation, support, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Perspecto Plans Pricing
  plan_count: 2
  slug: perspecto-io-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Perspecto Rate Limits
  slug: perspecto-io-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 21.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Perspecto Domain Security
  slug: perspecto-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: perspecto-io
tags:
- Company
- Mockups
- Design Tools
- 3D
- Screenshots
- MCP
- Image Editing
website: https://perspecto.io/
---
