---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: doc2mcp product documentation
  name: doc2mcp MCP Service
  slug: mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/doc2mcp-site/mcp/doc2mcp-site-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/doc2mcp-site-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/doc2mcp-site/hosts/doc2mcp-site-hosts.yml
  title: ''
  type: Hosts
  url: hosts/doc2mcp-site-hosts.yml
- group: other
  href: https://artifacts.apis.io/doc2mcp-site/vendors/doc2mcp-site-vendors.yml
  title: ''
  type: Vendors
  url: vendors/doc2mcp-site-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.doc2mcp.site/docs/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.doc2mcp.site/docs/privacy
- group: start
  title: ''
  type: Login
  url: https://www.doc2mcp.site/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.doc2mcp.site/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.doc2mcp.site/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/doc2mcp-site/security/doc2mcp-site-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doc2mcp-site-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://doc2mcp.site/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.doc2mcp.site/
- group: docs
  title: ''
  type: Documentation
  url: https://www.doc2mcp.site/docs
- group: company
  title: ''
  type: Blog
  url: https://www.doc2mcp.site/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.doc2mcp.site/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/doc2mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/doc2mcp/doc2mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/doc2mcp/doc2mcp-sdk
coverage:
  checked: '2026-10-29'
  detail: Docs are public HTML but no OpenAPI/GraphQL/AsyncAPI spec was found at any discovered host.
  evidence:
  - status: 404
    url: https://www.doc2mcp.site/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Doc2MCP provides a service that transforms any API documentation URL into a hosted MCP (Machine-Readable Code Prompt) server that can be consumed by AI agents such as Cursor, Claude, and Windsurf. It offers a no‑install, no‑API‑key solution with a web UI, CLI, marketplace of pre‑built integrations, transparent pricing plans, and open‑source tooling on GitHub. The platform enables developers to quickly generate AI‑ready documentation endpoints, improving code generation accuracy and reducing hallucinations.
image: https://doc2mcp.site/og-image-v2.png
layout: provider
modified: '2026-10-29'
name: doc2mcp-site
nav: Providers
network: true
overview: 'doc2mcp-site is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Documentation, AI Integration, MCP, Developer Tools, and No-Code.


  doc2mcp-site''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: doc2mcp-site Plans Pricing
  plan_count: 0
  slug: doc2mcp-site-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: doc2mcp-site Rate Limits
  slug: doc2mcp-site-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 16.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 21
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 60.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doc2mcp-site/doc2mcp-site-2026-11-03T130833.png
security:
- kind: authentication
  name: doc2mcp-site Authentication
  slug: doc2mcp-site-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: doc2mcp-site Domain Security
  slug: doc2mcp-site-domain-security
  summary_line: TLSv1.3 · HSTS
slug: doc2mcp-site
tags:
- API Documentation
- AI Integration
- MCP
- Developer Tools
- No-Code
website: https://doc2mcp.site/
---
