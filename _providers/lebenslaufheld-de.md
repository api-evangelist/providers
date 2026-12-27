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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint for integrating LebenslaufHeld AI-powered resume generation and checks into chat models. Provides PDF creation, ATS and completeness checks without account.
  name: LebenslaufHeld MCP
  slug: lebenslaufheld-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/lebenslaufheld-de/mcp/lebenslaufheld-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lebenslaufheld-de-mcp.yml
- group: other
  href: https://artifacts.apis.io/lebenslaufheld-de/hosts/lebenslaufheld-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lebenslaufheld-de-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://lebenslaufheld.de/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lebenslaufheld.de/datenschutz
- group: company
  title: ''
  type: Blog
  url: https://lebenslaufheld.de/blog
- group: auth
  href: https://artifacts.apis.io/lebenslaufheld-de/security/lebenslaufheld-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lebenslaufheld-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lebenslaufheld.de/
coverage:
  checked: '2026-11-15'
  detail: MCP endpoint provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://lebenslaufheld.de/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LebenslaufHeld provides an online platform for creating professional resumes and cover letters without a subscription. Users can design their CVs using over 40 templates, utilize AI-powered text optimization, and download PDFs for a one-time credit fee. The service stores data on German servers and offers tools such as ATS checks, job posting analysis, and career advice. It targets job seekers in Germany, Austria, and Switzerland, offering a free editor and paid credits for PDF downloads.
image: https://lebenslaufheld.de/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at lebenslaufheld.de.
  name: LebenslaufHeld MCP Server
  slug: lebenslaufheld-de-mcp-yml
modified: '2026-11-15'
name: LebenslaufHeld
nav: Providers
network: true
overview: 'LebenslaufHeld is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Resume Builder, Artificial Intelligence, Career Tools, and German.


  LebenslaufHeld''s developer surface includes signup flow, engineering blog, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lebenslaufheld-de/lebenslaufheld-de-2026-12-08T224232.png
security:
- kind: domain-security
  name: LebenslaufHeld Domain Security
  slug: lebenslaufheld-de-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lebenslaufheld-de
tags:
- Company
- Resume Builder
- Artificial Intelligence
- Career Tools
- German
website: https://lebenslaufheld.de/
---
