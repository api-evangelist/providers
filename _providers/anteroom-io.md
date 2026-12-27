---
access_model:
  confidence: medium
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Free, public, read-only remote MCP server (streamable HTTP, no authentication) returning US WARN Act layoff filings from state workforce agency records, monthly tech hiring velocity by role category, '
  name: Anteroom Tech Layoffs & Hiring MCP Server
  slug: anteroom-tech-layoffs-and-hiring-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/anteroom-io/plans/anteroom-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anteroom-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anteroom-io/conventions/anteroom-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/anteroom-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/anteroom-io/authentication/anteroom-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/anteroom-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/anteroom-io/mcp/anteroom-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/anteroom-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/anteroom-io/well-known/anteroom-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/anteroom-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/anteroom-io/hosts/anteroom-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/anteroom-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/anteroom-io/integrations/anteroom-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/anteroom-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/anteroom-io/security/anteroom-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anteroom-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://anteroom.io/
- group: start
  title: ''
  type: Login
  url: https://anteroom.io/sign-in
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://anteroom.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://anteroom.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orthus-studio
- group: commercial
  title: ''
  type: Pricing
  url: https://anteroom.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://anteroom.io/privacy-request
created: '2026-12-24'
description: 'Anteroom is a tailored resume and cover-letter service for tech job seekers: it surfaces tech roles gathered daily from job boards and generates an ATS-ready resume and matching cover letter for each one. It also publishes free public trackers of US tech WARN Act layoff filings (California, New York, Washington, Massachusetts, Texas) and monthly tech hiring velocity, and exposes that data to AI agents through a free, read-only, unauthenticated remote MCP server at anteroom.io/api/mcp, listed in the official MCP Registry as io.github.orthus-studio/anteroom-mcp.'
image: https://anteroom.io/opengraph-image?51a2a6a7972ae970
layout: provider
mcp_servers:
- description: Remote MCP server at anteroom.io over streamable HTTP; 4 tools listed.
  name: Anteroom MCP Server
  slug: anteroom-mcp
modified: '2026-12-24'
name: Anteroom
nav: Providers
network: true
overview: 'Anteroom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Hiring, Layoffs, and WARN Act.


  Anteroom''s developer surface includes authentication, pricing, and 13 more developer resources.'
plans:
- name: Anteroom Plans Pricing
  plan_count: 3
  slug: anteroom-io-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Anteroom Rate Limits
  slug: anteroom-io-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 23.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Anteroom Authentication
  slug: anteroom-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Anteroom Domain Security
  slug: anteroom-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anteroom-io
tags:
- Company
- Job
- Hiring
- Layoffs
- WARN Act
- Resume
- Careers
- Labor Market Data
- MCP
website: https://anteroom.io/
---
