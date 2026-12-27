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
  href: https://artifacts.apis.io/bullpenstrategygroup-com/llms/bullpenstrategygroup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bullpenstrategygroup-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bullpenstrategygroup-com/hosts/bullpenstrategygroup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bullpenstrategygroup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bullpenstrategygroup-com/vendors/bullpenstrategygroup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bullpenstrategygroup-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bullpenstrategygroup.com/newsroom/
- group: auth
  href: https://artifacts.apis.io/bullpenstrategygroup-com/security/bullpenstrategygroup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bullpenstrategygroup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bullpenstrategygroup.com/
coverage:
  checked: '2026-11-03'
  detail: Bullpen Strategy Group provides advisory services and does not expose a software API.
  evidence:
  - status: 0
    url: https://api.bullpenstrategygroup.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-11-03'
description: Bullpen Strategy Group (BSG) is a strategic advisory firm that helps clients solve problems, grow, and manage risk. It provides critical insights and solutions including strategic counsel, communications, research, analysis, media intelligence, and AI‑powered technology. Its clients include Fortune 500 companies, leading law firms, industry associations, and national coalitions, supported by a team of over 50 professionals.
image: https://bullpenstrategygroup.com/wp-content/uploads/2025/11/BSG-social.png
layout: provider
modified: '2026-11-03'
name: Bullpen Strategy Group
nav: Providers
network: true
overview: Bullpen Strategy Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advisory, Strategic, Communications, and Artificial Intelligence.
random_paper: 38
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bullpen Strategy Group Domain Security
  slug: bullpenstrategygroup-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bullpenstrategygroup-com
tags:
- Company
- Advisory
- Strategic
- Communications
- Artificial Intelligence
website: https://bullpenstrategygroup.com/
---
