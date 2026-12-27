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
  href: https://artifacts.apis.io/lapoliza-io/llms/lapoliza-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lapoliza-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/lapoliza-io/mcp/lapoliza-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lapoliza-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/lapoliza-io/hosts/lapoliza-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lapoliza-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lapoliza.io/terminos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lapoliza.io/privacidad
- group: auth
  href: https://artifacts.apis.io/lapoliza-io/security/lapoliza-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lapoliza-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lapoliza.io/
coverage:
  checked: '2026-12-25'
  detail: No public API documentation or developer program is available.
  evidence:
  - status: 404
    url: https://lapoliza.io/api
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: 'Atalaya · Los riesgos de tu ciudad is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://lapoliza.io/themes/custom/lapolizaio_custom/seo/og.png?v=2026b
layout: provider
mcp_servers:
- description: Remote MCP server at lapoliza.io.
  name: Atalaya · Los riesgos de tu ciudad MCP Server
  slug: lapoliza-io-mcp-yml
modified: '2026-12-25'
name: Atalaya · Los riesgos de tu ciudad
nav: Providers
network: true
overview: Atalaya · Los riesgos de tu ciudad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Colombia, Fintech, Digital, and Risk Management.
random_paper: 1
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Atalaya · Los riesgos de tu ciudad Domain Security
  slug: lapoliza-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lapoliza-io
tags:
- Insurance
- Colombia
- Fintech
- Digital
- Risk Management
website: https://lapoliza.io/
---
