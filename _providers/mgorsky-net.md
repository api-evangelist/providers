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
- group: auth
  href: https://artifacts.apis.io/mgorsky-net/security/mgorsky-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mgorsky-net-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mgorsky-net/llms/mgorsky-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mgorsky-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/mgorsky-net/mcp/mgorsky-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mgorsky-net-mcp.yml
- group: other
  href: https://artifacts.apis.io/mgorsky-net/hosts/mgorsky-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mgorsky-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/mgorsky-net/vendors/mgorsky-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mgorsky-net-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://mgorsky.net/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mgorsky.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mgorsky.net/privacy
- group: other
  title: ''
  type: Bio
  url: https://mgorsky.net/bio
coverage:
  checked: '2026-11-18'
  detail: No machine‑readable API specification or documentation was found on the provider's site.
  evidence:
  - status: 200
    url: https://mgorsky.net/
  - status: 406
    url: https://observatory.mgorsky.net/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Mikael Alemu Gorsky is an educator and researcher focusing on AI-driven software engineering and cognified systems. He runs the Observatory news platform, offers pro‑bono AI workshops for seniors, mentors startup competitions, and publishes academic work with over 100 citations. His programs include Agentic Software Engineering and Building Cognified Systems, aiming to structure human‑agent workflows for building software.
image: https://mgorsky.net/mikael-gorsky-1.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at observatory.mgorsky.net.
  name: Mikael Alemu Gorsky MCP Server
  slug: mgorsky-net-mcp-yml
modified: '2026-11-18'
name: Mikael Alemu Gorsky
nav: Providers
network: true
overview: Mikael Alemu Gorsky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Research, Artificial Intelligence, Software Engineering, and Open Source.
random_paper: 32
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 18.4
      score: 9.0
      weight: 0.15
    base: 9.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.82
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mikael Alemu Gorsky Domain Security
  slug: mgorsky-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mgorsky-net
tags:
- Education
- Research
- Artificial Intelligence
- Software Engineering
- Open Source
- Personal Site
website: https://mgorsky.net/
---
