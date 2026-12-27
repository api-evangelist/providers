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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FreeCV provides a resume builder web application. No public machine‑readable API contract was found; the pricing page describes the service.
  name: FreeCV API
  slug: freecv-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/freecv-org/plans/freecv-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freecv-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/freecv-org/llms/freecv-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freecv-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/freecv-org/mcp/freecv-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freecv-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/freecv-org/hosts/freecv-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freecv-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/freecv-org/vendors/freecv-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freecv-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freecv.org/tos
- group: start
  title: ''
  type: SignUp
  url: https://freecv.org/cv-examples/registered-nurse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freecv.org/privacy
- group: auth
  href: https://artifacts.apis.io/freecv-org/security/freecv-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freecv-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freecv.org/
- group: company
  title: ''
  type: Blog
  url: https://freecv.org/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://freecv.org/pricing
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite a pricing page describing the service.
  evidence:
  - status: 200
    url: https://freecv.org/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FreeCV offers a free, AI‑powered resume and CV builder that lets users create professional resumes in minutes without sign‑up, watermarks, or payment. The web app provides instant PDF download, ATS‑optimized formatting, and a library of templates, positioning itself as a no‑cost tool for job seekers.
image: https://freecv.org/og-join.png
layout: provider
mcp_servers:
- description: Remote MCP server at freecv.org.
  name: FreeCV MCP Server
  slug: freecv-org-mcp-yml
modified: '2026-11-08'
name: FreeCV
nav: Providers
network: true
overview: 'FreeCV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resume Builder, Artificial Intelligence, Free, and Job Search.


  FreeCV''s developer surface includes signup flow, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: FreeCV Plans Pricing
  plan_count: 4
  slug: freecv-org-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/freecv-org/freecv-org-2026-12-08T210738.png
security:
- kind: domain-security
  name: FreeCV Domain Security
  slug: freecv-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freecv-org
tags:
- Company
- Resume Builder
- Artificial Intelligence
- Free
- Job Search
website: https://freecv.org/
---
