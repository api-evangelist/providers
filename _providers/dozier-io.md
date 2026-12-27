---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- group: other
  href: https://artifacts.apis.io/dozier-io/hosts/dozier-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/dozier-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/dozier-io/vendors/dozier-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/dozier-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dozier-io/security/dozier-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dozier-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dozier.io/
coverage:
  checked: '2026-12-25'
  detail: dozier.io, www.dozier.io and the MCP Registry-advertised endpoint https://dozier.io/backend/mcp all return HTTP 503 with an iframe to DigitalOcean App Platform's "Application offline" archived-page, so the Exposure Audit MCP server listed on 2026-08-16 is no longer served.
  evidence:
  - status: 503
    url: https://dozier.io/
  - status: 503
    url: https://dozier.io/mcp
  - status: 503
    url: https://dozier.io/backend/mcp
  - status: 503
    url: https://www.dozier.io/
  reason: defunct
  state: none
created: '2026-12-24'
description: dozier.io published a free AI-visibility and competitive Exposure Audit for any domain, offered as a remote Model Context Protocol server (io.dozier/exposure-audit, streamable-http at https://dozier.io/backend/mcp) listed in the official MCP Registry on 2026-08-16 and advertised as needing no account and no API key. As of 2026-12-25 every dozier.io path, including the MCP endpoint, answers HTTP 503 with a DigitalOcean App Platform 'Application offline' archived-app page.
layout: provider
modified: '2026-12-25'
name: dozier.io
nav: Providers
network: true
overview: dozier.io is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Visibility, SEO, and Competitive Intelligence.
random_paper: 34
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.36
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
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
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: dozier.io Domain Security
  slug: dozier-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dozier-io
tags:
- Company
- MCP
- AI Visibility
- SEO
- Competitive Intelligence
website: https://dozier.io/
---
