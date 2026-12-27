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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/prognyx-com/llms/prognyx-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prognyx-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/prognyx-com/mcp/prognyx-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/prognyx-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/prognyx-com/hosts/prognyx-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prognyx-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/prognyx-com/vendors/prognyx-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prognyx-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/prognyx-com/security/prognyx-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prognyx-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prognyx.com/
- group: company
  title: ''
  type: About
  url: https://www.prognyx.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prognyx.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prognyx.com/terms
- group: company
  title: ''
  type: Blog
  url: https://www.prognyx.com/blog
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://www.prognyx.com/api/mcp
  - status: 200
    url: https://prognyx.com/
  reason: no-developer-program
  state: none
created: '2026-11-21'
description: Prognyx provides decision‑ready competitive intelligence briefings for oncology assets. Founded by Rali Filali, the company designs a proprietary method to analyze the competitive landscape, delivering concise, actionable insights within five business days. Their service helps pharmaceutical and biotech teams assess competitors, clinical trial designs, and regulatory developments, enabling faster strategic decisions.
image: https://www.prognyx.com/assets/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.prognyx.com.
  name: Prognyx MCP Server
  slug: prognyx-com-mcp-yml
modified: '2026-11-21'
name: Prognyx
nav: Providers
network: true
overview: 'Prognyx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Oncology, Competitive Intelligence, Pharma, Biotechnology, and Data Analytics.


  Prognyx''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Prognyx Domain Security
  slug: prognyx-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prognyx-com
tags:
- Oncology
- Competitive Intelligence
- Pharma
- Biotechnology
- Data Analytics
website: https://prognyx.com/
---
