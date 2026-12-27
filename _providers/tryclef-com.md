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
    agent_skills: documented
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
    markdown_negotiation: true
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tryclef-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/tryclef-com/llms/tryclef-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryclef-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tryclef-com/hosts/tryclef-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryclef-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryclef-com/vendors/tryclef-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryclef-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://tryclef.com/login
- group: other
  title: ''
  type: Leadership
  url: https://tryclef.com/team
- group: auth
  href: https://artifacts.apis.io/tryclef-com/security/tryclef-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryclef-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryclef.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tryclef.com/mcp
- group: company
  title: ''
  type: Blog
  url: https://tryclef.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryclef.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryclef.com/terms
coverage:
  checked: '2026-11-27'
  detail: MCP documentation page is HTML with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://tryclef.com/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Clef is a platform that aggregates over 125,000 small‑business‑for‑sale listings from hundreds of brokers and marketplaces into a single searchable feed. It offers AI‑driven deal assistance, a shareable buyer profile, pipeline tracking, and an MCP server for AI agents. Operated by Clef Technologies Inc., it serves SMB acquisition entrepreneurs, search‑fund investors, and individual buyers looking to purchase a business.
image: https://tryclef.com/opengraph-image?ea21e5249dc3027b
layout: provider
modified: '2026-11-27'
name: Clef
nav: Providers
network: true
overview: 'Clef is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Artificial Intelligence, Business For Sale, and Small Business.


  Clef''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.07
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 17.9
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.1
  provenance:
    mcp: derived
    skills: unknown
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
security:
- kind: domain-security
  name: Clef Domain Security
  slug: tryclef-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tryclef-com
tags:
- Company
- Marketplace
- Artificial Intelligence
- Business For Sale
- Small Business
website: https://tryclef.com/
---
