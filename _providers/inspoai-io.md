---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets AI agents search real websites for design inspiration, generate and edit responsive HTML/Tailwind UI screens, recreate screens from scr
  name: InspoAI MCP Server
  slug: inspoai-mcp
- description: 'Free, no-login remote MCP server that searches a library of motion graphics references and returns a SKILL.md describing a chosen video scene by scene, so an agent can rebuild it with the user brand; '
  name: Inspo Motion MCP Server
  slug: inspo-motion-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/inspoai-io/rate-limits/inspoai-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inspoai-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inspoai-io/plans/inspoai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inspoai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inspoai-io/conventions/inspoai-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inspoai-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inspoai-io/authentication/inspoai-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inspoai-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/inspoai-io/scopes/inspoai-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/inspoai-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/inspoai-io/llms/inspoai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inspoai-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/inspoai-io/well-known/inspoai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inspoai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/inspoai-io/hosts/inspoai-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/inspoai-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/inspoai-io/vendors/inspoai-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/inspoai-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/inspoai-io/packages/inspoai-io-packages.yml
  title: ''
  type: SDKs
  url: packages/inspoai-io-packages.yml
- group: build
  href: https://artifacts.apis.io/inspoai-io/packages/inspoai-io-packages.yml
  title: ''
  type: Packages
  url: packages/inspoai-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/inspoai-io/security/inspoai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inspoai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inspoai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.inspoai.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.inspoai.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.inspoai.io/browse/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.inspoai.io/browse/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.inspoai.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.inspoai.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.inspoai.io/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Inspoai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/inspoai-studio/inspoai-studio
- group: operate
  title: ''
  type: Support
  url: https://www.inspoai.io/contact
- group: company
  title: ''
  type: About
  url: https://www.inspoai.io/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.inspoai.io/privacy-policy
created: '2026-12-25'
description: InspoAI (Inspo AI) is a Chennai-based AI design workspace for UI designers, frontend engineers and marketing teams. It offers AI search over curated real product screens and websites, moodboards, a brand scanner, screenshot-to-Figma conversion and prompt-to-UI generation, with an MIT-licensed self-hostable open-source edition. Its developer surface is a remote Model Context Protocol server at app.inspoai.io/mcp (OAuth or API key) that lets agents find website inspiration, generate and edit responsive Tailwind screens, extract brand kits, use design systems, fetch icons and keep moodboards, plus a free, no-login Inspo Motion MCP for motion graphics skills.
image: https://app.inspoai.io/mcp-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.inspoai.io requiring OAuth.
  name: InspoAI MCP Server
  slug: inspoai-io-mcp-yml
modified: '2026-12-25'
name: InspoAI
nav: Providers
network: true
overview: 'InspoAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, UI Design, Design Inspiration, and MCP.


  InspoAI''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, support, and 19 more developer resources.'
plans:
- name: InspoAI Plans Pricing
  plan_count: 3
  slug: inspoai-io-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: InspoAI Rate Limits
  slug: inspoai-io-rate-limits
scopes:
- name: InspoAI Scopes
  scope_count: 1
  slug: inspoai-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 31.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: InspoAI Authentication
  slug: inspoai-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: InspoAI Domain Security
  slug: inspoai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inspoai-io
tags:
- Company
- Design
- UI Design
- Design Inspiration
- MCP
- Artificial Intelligence
- Open Source
- Figma
website: https://www.inspoai.io/
---
