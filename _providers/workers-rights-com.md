---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: listed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing access to employment law resources, rights checks and legal guidance as documented on the Workers' Rights website.
  name: Workers' Rights API
  slug: workers-rights-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/workers-rights-com/llms/workers-rights-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workers-rights-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/workers-rights-com/mcp/workers-rights-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/workers-rights-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/workers-rights-com/well-known/workers-rights-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workers-rights-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/workers-rights-com/hosts/workers-rights-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workers-rights-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/workers-rights-com/vendors/workers-rights-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workers-rights-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.workers-rights.com/rulings/industry/media
- group: start
  title: ''
  type: Login
  url: https://www.workers-rights.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.workers-rights.com/whats-new
- group: auth
  href: https://artifacts.apis.io/workers-rights-com/security/workers-rights-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workers-rights-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workers-rights.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.workers-rights.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workers-rights.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workers-rights.com/terms
- group: company
  title: ''
  type: About
  url: https://www.workers-rights.com/about
coverage:
  checked: '2026-11-29'
  detail: Documentation pages are plain HTML without machine‑readable specs.
  evidence:
  - status: 200
    url: https://www.workers-rights.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Workers' Rights is a free, public-interest platform providing tools and resources for employees to understand employment protections, document workplace issues, and access legal guidance without requiring sign‑up. Built by Growth Stack Technologies, it offers privacy‑focused, encrypted record‑keeping, AI‑assisted rights checks, and connections to attorneys, aiming to empower workers to protect their rights and navigate EEOC processes.
image: https://www.workers-rights.com/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.workers-rights.com.
  name: Workers' Rights MCP Server
  slug: workers-rights-com-mcp-yml
modified: '2026-11-28'
name: Workers' Rights
nav: Providers
network: true
overview: 'Workers'' Rights is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employment, Legal Tech, Workers, Privacy, and Open Source.


  Workers'' Rights'' developer surface includes changelog, documentation, and 12 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 18.8
      score: 9.6
      weight: 0.15
    base: 16.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Workers' Rights Domain Security
  slug: workers-rights-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: workers-rights-com
tags:
- Employment
- Legal Tech
- Workers
- Privacy
- Open Source
website: https://workers-rights.com/
---
