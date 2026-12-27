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
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP, registry name io.cloudresume/resume-builder) that exposes the same operations as the cloudresume.io dashboard as agent tools - listing, reading, '
  name: cloudresume.io MCP Server
  slug: cloudresume-io-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/cloudresume-io/integrations/cloudresume-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cloudresume-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudresume-io/vendors/cloudresume-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudresume-io-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/cloudresume-io/plans/cloudresume-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudresume-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudresume-io/conventions/cloudresume-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudresume-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudresume-io/authentication/cloudresume-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudresume-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudresume-io/scopes/cloudresume-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudresume-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudresume-io/conformance/cloudresume-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudresume-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudresume-io/mcp/cloudresume-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cloudresume-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cloudresume-io/well-known/cloudresume-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudresume-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudresume-io/hosts/cloudresume-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudresume-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/cloudresume-io/security/cloudresume-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudresume-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudresume.io/
- group: company
  title: ''
  type: Blog
  url: https://cloudresume.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cloudresume.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://cloudresume.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://cloudresume.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://cloudresume.io/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cloudresume.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cloudresume.io/privacy
- group: commercial
  href: https://artifacts.apis.io/cloudresume-io/terms/cloudresume-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cloudresume-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cloudresume-io/privacy/cloudresume-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cloudresume-io-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/cloudresume-io/ai-preferences/cloudresume-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cloudresume-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cloudresume-io/data-license/cloudresume-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cloudresume-io-data-license.yml
created: '2026-11-04'
description: cloudresume.io is an AI-powered online resume builder that bills itself as "the fastest, most affordable resume builder" for every profession. It offers a structured resume editor built on JSON Resume data with import from GitHub or JSON Resume, ATS-friendly templates, an AI copilot for bullet points and summaries, resume scoring, tailored cover letter generation, PDF export, and one-click publishing of a resume as a website (with custom domains on Pro). Plans range from Free to Pro ($3/mo) and Pro + AI ($10/mo, billed annually), and Pro includes an AI agent connection via MCP so Claude, Cursor, Windsurf and other MCP-compatible clients can update resumes, sync GitHub and generate PDFs from a chat.
image: https://cloudresume.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at cloudresume.io over streamable HTTP requiring OAuth; 14 tools listed.
  name: cloudresume.io MCP Server
  slug: cloudresume-io-mcp-server
modified: '2026-11-04'
name: cloudresume.io
nav: Providers
network: true
overview: 'cloudresume.io is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resume, Resume Builder, Careers, and Artificial Intelligence.


  cloudresume.io''s developer surface includes authentication, engineering blog, pricing, support, signup flow, and 18 more developer resources.'
plans:
- name: cloudresume.io Plans Pricing
  plan_count: 3
  slug: cloudresume-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: cloudresume.io Rate Limits
  slug: cloudresume-io-rate-limits
scopes:
- name: cloudresume.io Scopes
  scope_count: 6
  slug: cloudresume-io-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.8
      facet: regulatory
      mean: 15.1
      score: 27.1
      weight: 0.15
    base: 29.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.29
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: cloudresume.io Authentication
  slug: cloudresume-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cloudresume.io Domain Security
  slug: cloudresume-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudresume-io
tags:
- Company
- Resume
- Resume Builder
- Careers
- Artificial Intelligence
- Cover Letters
- JSON Resume
- MCP
website: https://cloudresume.io/
---
