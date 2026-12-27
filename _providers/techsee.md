---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    mcp_server: platform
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/techsee/security/techsee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/techsee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://techsee.com/
- group: company
  title: ''
  type: About
  url: https://techsee.com/about-us/
- group: build
  title: ''
  type: Integrations
  url: https://techsee.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://techsee.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://techsee.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://techsee.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://techsee.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://techsee.atlassian.net/servicedesk/customer/portal/5
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TechSeeDev
- group: start
  title: ''
  type: Login
  url: https://app.techsee.me/
- group: build
  href: https://artifacts.apis.io/techsee/packages/techsee-packages.yml
  title: ''
  type: Packages
  url: packages/techsee-packages.yml
- group: build
  href: https://artifacts.apis.io/techsee/packages/techsee-packages.yml
  title: ''
  type: SDKs
  url: packages/techsee-packages.yml
- group: agent
  href: https://artifacts.apis.io/techsee/llms/techsee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/techsee-llms.txt
- group: commercial
  href: https://artifacts.apis.io/techsee/plans/techsee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/techsee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/techsee/rate-limits/techsee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/techsee-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/techsee/mcp/techsee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/techsee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/techsee/well-known/techsee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/techsee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/techsee/authentication/techsee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/techsee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/techsee/scopes/techsee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/techsee-scopes.yml
- group: design
  href: https://artifacts.apis.io/techsee/conformance/techsee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/techsee-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/techsee/terms/techsee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/techsee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/techsee/privacy/techsee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/techsee-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/techsee/data-license/techsee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/techsee-data-license.yml
created: '2026-08-29'
description: TechSee is an Israeli-founded customer-experience software company that builds visual assistance and visual agentic AI for customer service, contact centers and field service. Its platform — TechSee Live for agent-guided visual sessions and Sophie AI for autonomous multimodal virtual agents — combines live video, computer vision, augmented reality overlays and screen sharing so that a support agent or an AI agent can see what a customer sees and guide them to a resolution. TechSee sells into telecommunications, insurance, utilities, consumer electronics, home builders, medical devices, retail and BPO, and markets an "open integration platform" of APIs plus prebuilt connectors for Salesforce, ServiceNow, Zendesk, Amazon Connect, Oracle, Pega, Microsoft Dynamics 365, Amdocs and CSG. Public developer artifacts are limited to an iOS mobile SDK on GitHub; the API reference itself is not published publicly.
image: https://techsee.com/wp-content/uploads/2024/08/logos-03.svg
layout: provider
mcp_servers:
- description: TechSee serves a live, OAuth-protected Model Context Protocol server from its own domain. It was found not from any TechSee documentation — TechSee documents no MCP surface anywhere — but from RFC 972
  name: TechSee MCP Server
  slug: techsee-mcp-server
modified: '2026-08-29'
name: TechSee
nav: Providers
network: true
overview: 'TechSee is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual Assistance, Customer Experience, Customer Service, and Contact Center.


  TechSee''s developer surface includes engineering blog, pricing, support, authentication, and 20 more developer resources.'
plans:
- name: TechSee Plans Pricing
  plan_count: 0
  slug: techsee-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: TechSee Rate Limits
  slug: techsee-rate-limits
scopes:
- name: TechSee Scopes
  scope_count: 1
  slug: techsee-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.32
      facet: regulatory
      mean: 20.4
      score: 22.5
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 51.7
    operational_transparency: 4.8
  previous_composite: 22.8
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/techsee/techsee-2026-09-02T162706.png
security:
- kind: authentication
  name: TechSee Authentication
  slug: techsee-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TechSee Domain Security
  slug: techsee-domain-security
  summary_line: TLSv1.3 · HSTS
slug: techsee
tags:
- Company
- Visual Assistance
- Customer Experience
- Customer Service
- Contact Center
- Computer Vision
- Augmented Reality
- Artificial Intelligence
- Field Service Management
- Remote Support
- Video
- Telecommunications
website: https://techsee.com/
---
