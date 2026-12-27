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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/jobily-gr/llms/jobily-gr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobily-gr-llms.txt
- group: agent
  href: https://artifacts.apis.io/jobily-gr/mcp/jobily-gr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jobily-gr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/jobily-gr/well-known/jobily-gr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobily-gr-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobily-gr/hosts/jobily-gr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobily-gr-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobily-gr/vendors/jobily-gr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobily-gr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jobily.gr/Terms/Terms/
- group: operate
  title: ''
  type: Support
  url: https://jobily.gr/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jobily.gr/Terms/PrivacyPolicy/
- group: start
  title: ''
  type: Login
  url: https://jobily.gr/login
- group: company
  title: ''
  type: Blog
  url: https://jobily.gr/blog/10-epaggelmata-merikhs-apasxolhshs-ellada
- group: docs
  title: ''
  type: Documentation
  url: https://dev.jobily.gr/
- group: auth
  href: https://artifacts.apis.io/jobily-gr/security/jobily-gr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobily-gr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobily.gr/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jobily.gr/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-13'
  detail: OpenAPI spec endpoints returned HTTP 403, no machine‑readable documentation found.
  evidence:
  - status: 403
    url: https://api.jobily.gr/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Jobily.gr is a Greek job recruitment platform that connects employers and job seekers across Greece. It offers a searchable database of thousands of job listings from various sectors such as retail, IT, finance, hospitality, and logistics. Users can create profiles, upload resumes, and apply directly through the site. The platform also provides pricing plans for employers, AI‑assisted resume building tools, and a blog with career advice and market insights.
image: https://r2.jobily.gr/Jobily_Full_1200x630.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.jobily.gr.
  name: Jobily MCP Server
  slug: jobily-gr-mcp-yml
modified: '2026-11-12'
name: Jobily
nav: Providers
network: true
overview: 'Jobily is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job, Recruiting, Greece, Careers, and Hiring.


  Jobily''s developer surface includes support, engineering blog, documentation, and 11 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - greece
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - italy-southern-europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobily-gr/jobily-gr-2026-12-08T221917.png
security:
- kind: domain-security
  name: Jobily Domain Security
  slug: jobily-gr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: jobily-gr
tags:
- Job
- Recruiting
- Greece
- Careers
- Hiring
website: https://jobily.gr/
---
