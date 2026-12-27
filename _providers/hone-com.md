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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hone-com/llms/hone-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hone-com-llms.txt
- group: other
  href: https://artifacts.apis.io/hone-com/hosts/hone-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hone-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hone-com/vendors/hone-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hone-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hone-com/security/hone-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hone-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hone.com/
- group: company
  title: ''
  type: Blog
  url: https://hone.com/blog/
- group: other
  title: ''
  type: RSS
  url: https://hone.com/rss.xml
- group: operate
  title: ''
  type: Support
  url: https://hone.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hone.com/privacy/
- group: company
  title: ''
  type: Careers
  url: https://hone.com/careers/
- group: operate
  title: ''
  type: ContactSales
  url: https://hone.com/contact-sales/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honelabs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/hone
created: '2026-12-16'
description: 'Hone is an applied research lab building "AI Engines": persistent agents that live inside an organization. Assigned an outcome, an Engine onboards itself, works alongside the team, and improves over time, with a governance layer that brings skills and MCP-connected tools together under organizational control, built-in evaluation, agent orchestration, and an engine repository. Hone announced a seed round led by Benchmark and Index Ventures. Its site publishes a blog, careers, help and privacy pages; no public developer API documentation was found on hone.com.'
image: https://hone.com/og-image.jpg
layout: provider
modified: '2026-12-16'
name: Hone
nav: Providers
network: true
overview: 'Hone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Autonomous Agents, and Enterprise Software.


  Hone''s developer surface includes engineering blog, support, and 11 more developer resources.'
plans:
- name: Hone Plans Pricing
  plan_count: 0
  slug: hone-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Hone Rate Limits
  slug: hone-com-rate-limits
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 15.1
      score: 7.3
      weight: 0.15
    base: 8.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.47
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hone Domain Security
  slug: hone-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hone-com
tags:
- Company
- Artificial Intelligence
- AI Agents
- Autonomous Agents
- Enterprise Software
- Agent Orchestration
- MCP
website: https://hone.com/
---
