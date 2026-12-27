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
    agent_card: flavored
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/raintreeminerals-com/llms/raintreeminerals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/raintreeminerals-com-llms.txt
- group: other
  href: https://artifacts.apis.io/raintreeminerals-com/a2a/raintreeminerals-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/raintreeminerals-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/raintreeminerals-com/mcp/raintreeminerals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/raintreeminerals-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/raintreeminerals-com/well-known/raintreeminerals-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/raintreeminerals-com-security.txt
- group: agent
  href: https://artifacts.apis.io/raintreeminerals-com/well-known/raintreeminerals-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/raintreeminerals-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/raintreeminerals-com/hosts/raintreeminerals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/raintreeminerals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/raintreeminerals-com/vendors/raintreeminerals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/raintreeminerals-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zacharyr0th
- group: auth
  href: https://artifacts.apis.io/raintreeminerals-com/security/raintreeminerals-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/raintreeminerals-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/raintreeminerals-com/security/raintreeminerals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/raintreeminerals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://raintreeminerals.com/
- group: company
  title: ''
  type: Blog
  url: https://raintreeminerals.com/blog
- group: other
  title: ''
  type: Reports
  url: https://raintreeminerals.com/reports
- group: company
  title: ''
  type: About
  url: https://raintreeminerals.com/about
- group: operate
  title: ''
  type: Contact
  url: https://raintreeminerals.com/contact
- group: auth
  title: ''
  type: Security
  url: https://raintreeminerals.com/security
- group: auth
  title: ''
  type: Disclosure
  url: https://raintreeminerals.com/disclosure
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://raintreeminerals.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://raintreeminerals.com/terms
coverage:
  checked: '2026-11-22'
  detail: The provider’s docs are served as a JavaScript‑rendered site with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://raintreeminerals.com/api-catalog.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Raintree Minerals, a brand of FinSync LLC, provides supplier evidence reviews for critical‑material decisions. The platform aggregates public research, government data, and company filings to help manufacturers evaluate mineral suppliers. It offers detailed reports, risk analyses, and decision‑support tools, aiming to improve supply‑chain transparency and reduce uncertainty in sourcing critical minerals.
image: https://raintreeminerals.com/og?title=Raintree+Minerals+%7C+Supplier+Evidence+Reviews&description=Source-linked+evidence+reviews+for+critical-material+supplier+and+project+decisions.
layout: provider
mcp_servers:
- description: Remote MCP server at raintreeminerals.com.
  name: Raintree Minerals MCP Server
  slug: raintreeminerals-com-mcp-yml
modified: '2026-11-22'
name: Raintree Minerals
nav: Providers
network: true
overview: 'Raintree Minerals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Minerals, Supplier Evidence, Risk Analysis, Supply Chain, and Fintech.


  Raintree Minerals'' developer surface includes engineering blog and 18 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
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
    developer_ergonomics: 2.3
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Raintree Minerals Domain Security
  slug: raintreeminerals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Raintree Minerals Vulnerability Disclosure
  slug: raintreeminerals-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: raintreeminerals-com
tags:
- Minerals
- Supplier Evidence
- Risk Analysis
- Supply Chain
- Fintech
website: https://raintreeminerals.com/
---
