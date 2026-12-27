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
  href: https://artifacts.apis.io/infinivoai-eu/llms/infinivoai-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/infinivoai-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/infinivoai-eu/mcp/infinivoai-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/infinivoai-eu-mcp.yml
- group: other
  href: https://artifacts.apis.io/infinivoai-eu/hosts/infinivoai-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infinivoai-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/infinivoai-eu/vendors/infinivoai-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infinivoai-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/infinivoai-eu/security/infinivoai-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infinivoai-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infinivoai.eu/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infinivoai.eu/privacy
coverage:
  checked: '2026-11-12'
  detail: Documentation site is a JavaScript‑rendered portal with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://portal.infinivoai.eu/sign-in
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: Infinivo provides AI-powered front desk services for law firms, handling calls, chats, and emails to qualify leads and schedule consultations. Their platform offers specialized intake solutions for personal injury, criminal defense, and immigration law, integrating with tools like Clio Grow. By automating initial client interactions, Infinivo aims to increase firm efficiency and capture more qualified cases, while offering demos and pricing options for firms to try the service.
image: https://infinivoai.eu/assets/og-card.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at infinivoai.eu.
  name: Infinivo MCP Server
  slug: infinivoai-eu-mcp-yml
modified: '2026-11-12'
name: Infinivo
nav: Providers
network: true
overview: Infinivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Legal Tech, Front Desk, Automation, and Software-as-a-Service.
random_paper: 11
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 7.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.26
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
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
  previous_composite: 6.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infinivoai-eu/infinivoai-eu-2026-12-08T220453.png
security:
- kind: domain-security
  name: Infinivo Domain Security
  slug: infinivoai-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: infinivoai-eu
tags:
- Artificial Intelligence
- Legal Tech
- Front Desk
- Automation
- Software-as-a-Service
website: https://infinivoai.eu/
---
