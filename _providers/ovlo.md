---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ovlo/plans/ovlo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ovlo-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ovlo/hosts/ovlo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ovlo-hosts.yml
- group: other
  href: https://artifacts.apis.io/ovlo/vendors/ovlo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ovlo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ovlo/security/ovlo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovlo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ovlo.ai
coverage:
  checked: '2026-12-23'
  detail: Ovlo sells a done-for-you recruiting service (its FAQ says clients never use any software); ovlo.ai is a one-page site that answers every path including /docs, /privacy and /.well-known/security.txt with the homepage, api.ovlo.ai fails its TLS handshake (Cloudflare 525), and no OpenAPI, GraphQL, MCP, llms.txt, SDK or Zapier/n8n listing exists.
  evidence:
  - status: 200
    url: https://ovlo.ai
  - status: 200
    url: https://ovlo.ai/docs
  - status: 525
    url: https://api.ovlo.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Ovlo is a Y Combinator-backed, AI-native recruiting firm that runs the top of a company's hiring funnel as an embedded service. Its own people-search engine reads LinkedIn, GitHub, company sites, talks and posts to find candidates, its recruiters approve and screen every name, and outreach goes out in the client's name with screened candidates delivered into the client's Slack and ATS, for one monthly fee per role with no placement fee. Ovlo publishes no public API, SDK or developer program.
layout: provider
modified: '2026-12-23'
name: Ovlo
nav: Providers
network: true
overview: Ovlo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, AI Recruiting, Hiring, Embedded Recruiting, and Talent Sourcing.
plans:
- name: Ovlo Plans Pricing
  plan_count: 1
  slug: ovlo-plans-pricing
random_paper: 8
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ovlo Domain Security
  slug: ovlo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ovlo
tags:
- Recruiting
- AI Recruiting
- Hiring
- Embedded Recruiting
- Talent Sourcing
- Artificial Intelligence
website: https://ovlo.ai
---
