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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fintalio-com/llms/fintalio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fintalio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fintalio-com/hosts/fintalio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fintalio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fintalio-com/vendors/fintalio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fintalio-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://fintalio.com/login
- group: company
  title: ''
  type: Blog
  url: https://fintalio.com/blog
- group: auth
  href: https://artifacts.apis.io/fintalio-com/security/fintalio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintalio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintalio.com/
coverage:
  checked: '2026-11-08'
  detail: No public developer documentation or API specification was found on the provider's website.
  evidence:
  - status: 200
    url: https://fintalio.com/
  reason: no-developer-program
  state: none
created: '2026-11-08'
description: Fintalio provides a LinkedIn outreach platform for humans and AI agents, offering automated sequences, a native MCP server, and robust anti-flag safeguards. Users can import contacts, launch personalized sequences, and orchestrate outreach via MCP, with pricing starting at €69 per month. The service emphasizes AI-driven automation, compliance, and seamless integration with LinkedIn.
image: https://fintalio.com/og-image.png
layout: provider
modified: '2026-11-08'
name: Fintalio
nav: Providers
network: true
overview: 'Fintalio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LinkedIn, Automation, AI Agents, and MCP.


  Fintalio''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.19
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fintalio Domain Security
  slug: fintalio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fintalio-com
tags:
- Company
- LinkedIn
- Automation
- AI Agents
- MCP
website: https://fintalio.com/
---
