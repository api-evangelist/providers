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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lexregpulse-com/llms/lexregpulse-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lexregpulse-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/lexregpulse-com/mcp/lexregpulse-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lexregpulse-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lexregpulse-com/well-known/lexregpulse-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lexregpulse-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lexregpulse-com/hosts/lexregpulse-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lexregpulse-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lexregpulse-com/vendors/lexregpulse-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lexregpulse-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lexregpulse.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lexregpulse.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://lexregpulse.com/blog
- group: auth
  href: https://artifacts.apis.io/lexregpulse-com/security/lexregpulse-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lexregpulse-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lexregpulse.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lexregpulse.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-15'
  detail: API reference page https://lexregpulse.com/api returns 404, and no OpenAPI or other machine-readable contract was found.
  evidence:
  - status: 404
    url: https://lexregpulse.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LexRegPulse provides AI‑driven banking regulatory intelligence, delivering daily briefings, weekly digests, and podcasts that summarize overnight developments from the OCC, Fed, FDIC, CFPB and state regulators. Their platform aggregates primary source documents, applies sentiment analysis, and offers actionable insights for banks, fintechs, law firms and compliance teams.
image: https://lexregpulse.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at lexregpulse.com.
  name: LexRegPulse MCP Server
  slug: lexregpulse-com-mcp-yml
modified: '2026-11-15'
name: LexRegPulse
nav: Providers
network: true
overview: 'LexRegPulse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Regulatory, Artificial Intelligence, Fintech, and Data.


  LexRegPulse''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 20.4
      score: 7.4
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 8.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lexregpulse-com/lexregpulse-com-2026-12-08T224526.png
security:
- kind: domain-security
  name: LexRegPulse Domain Security
  slug: lexregpulse-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lexregpulse-com
tags:
- Banking
- Regulatory
- Artificial Intelligence
- Fintech
- Data
website: https://lexregpulse.com/
---
