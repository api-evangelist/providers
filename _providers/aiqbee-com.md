---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Aiqbee MCP integration, providing access to team knowledge via MCP servers.
  name: Aiqbee MCP API
  slug: aiqbee-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aiqbee-com/plans/aiqbee-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiqbee-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aiqbee-com/llms/aiqbee-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiqbee-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aiqbee-com/hosts/aiqbee-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aiqbee-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiqbee-com/vendors/aiqbee-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aiqbee-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aiqbee.com/press/teams-app-launch
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aiqbee
- group: auth
  href: https://artifacts.apis.io/aiqbee-com/security/aiqbee-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiqbee-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiqbee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aiqbee.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://aiqbee.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://aiqbee.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://aiqbee.com/about
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/aiqbee/aiqbee-ai
coverage:
  checked: '2026-11-01'
  detail: Developers page is a JavaScript-rendered site with no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://aiqbee.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: Aiqbee offers an enterprise AI memory platform that lets organizations centralize documents, URLs and institutional knowledge into AI‑ready “Brains” that can be accessed from IDEs, Microsoft Teams and any MCP‑compatible application. The service includes governance controls, audit trails and data protection features, and is sold on a per‑user subscription starting at $15 per user per month.
image: https://www.aiqbee.com/og-image.png
layout: provider
modified: '2026-11-01'
name: Aiqbee
nav: Providers
network: true
overview: 'Aiqbee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Memory, Enterprise Knowledge, LLM Governance, Teams Integration, and Developer Tools.


  Aiqbee''s developer surface includes documentation, pricing, engineering blog, getting-started guide, and 9 more developer resources.'
plans:
- name: Aiqbee Plans Pricing
  plan_count: 6
  slug: aiqbee-com-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 18.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 19.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 66.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/aiqbee-com/aiqbee-com-2026-12-08T092314.png
security:
- kind: domain-security
  name: Aiqbee Domain Security
  slug: aiqbee-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aiqbee-com
tags:
- AI Memory
- Enterprise Knowledge
- LLM Governance
- Teams Integration
- Developer Tools
- AI Marketplace
website: https://aiqbee.com/
---
