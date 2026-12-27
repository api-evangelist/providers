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
  href: https://artifacts.apis.io/airiskmanagement-ca/llms/airiskmanagement-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/airiskmanagement-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/airiskmanagement-ca/mcp/airiskmanagement-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/airiskmanagement-ca-mcp.yml
- group: other
  href: https://artifacts.apis.io/airiskmanagement-ca/hosts/airiskmanagement-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/airiskmanagement-ca-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://airiskmanagement.ca/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://airiskmanagement.ca/privacy
- group: company
  title: ''
  type: Blog
  url: https://airiskmanagement.ca/blog
- group: auth
  href: https://artifacts.apis.io/airiskmanagement-ca/security/airiskmanagement-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/airiskmanagement-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://airiskmanagement.ca/
- group: other
  href: https://artifacts.apis.io/airiskmanagement-ca/privacy/airiskmanagement-ca-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/airiskmanagement-ca-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/airiskmanagement-ca/data-license/airiskmanagement-ca-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/airiskmanagement-ca-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://ailist.airiskmanagement.ca/mcp
  - status: 200
    url: https://airiskmanagement.ca/
  reason: no-developer-program
  state: none
created: '2026-11-01'
description: Aeon AI Risk Management provides AI consulting, private AI deployment, and cybersecurity services. They help organizations implement AI workflows, set up private AI environments, strengthen cybersecurity, and establish practical AI governance. Their offerings include AI implementation, private AI setup, AI governance, security assessments, and research, targeting enterprises seeking controlled, secure AI solutions.
image: https://d2xsxph8kpxj0f.cloudfront.net/310519663219538527/4PTvb7yNNDzGtkchndPoyy/AeonLogo_black_a7962169.png
layout: provider
mcp_servers:
- description: Remote MCP server at ailist.airiskmanagement.ca.
  name: Aeon AI Risk Management MCP Server
  slug: airiskmanagement-ca-mcp-yml
modified: '2026-11-01'
name: Aeon AI Risk Management
nav: Providers
network: true
overview: 'Aeon AI Risk Management is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Cybersecurity, Private AI, and Risk Management.


  Aeon AI Risk Management''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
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
  previous_composite: 10.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/airiskmanagement-ca/airiskmanagement-ca-2026-12-08T092355.png
security:
- kind: domain-security
  name: Aeon AI Risk Management Domain Security
  slug: airiskmanagement-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: airiskmanagement-ca
tags:
- Artificial Intelligence
- Consulting
- Cybersecurity
- Private AI
- Risk Management
website: https://airiskmanagement.ca/
---
