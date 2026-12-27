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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.oak.id/blog
- group: company
  title: ''
  type: Website
  url: https://www.oak.id/
- group: start
  title: ''
  type: Login
  url: https://app.oak.id/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oak.id/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oak-identity-security-os/
- group: auth
  href: https://artifacts.apis.io/oak/security/oak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oak-domain-security.yml
- group: other
  href: https://artifacts.apis.io/oak/privacy/oak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oak-privacy-policy.yml
created: '2026-07-17'
description: Oak is an AI-native identity operating system that governs human, machine, and AI-agent identities from a single platform. Its Identity Intelligence Layer unifies identity data into a graph that serves as a foundational security layer, paired with Agentic Identity governance for AI agents, a Connect Any connector layer spanning on-premises, SaaS, cloud, and custom systems, and White Glove enterprise onboarding services. Oak is an early-stage, enterprise/sales-led identity-security company backed by CRV; it currently exposes a customer login app but no public API, developer portal, or documentation.
image: https://cdn.prod.website-files.com/699c31f14c21ca84334d5864/6a5757798982dd6532c4b7e4_Webclip.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.oak.id over HTTP.
  name: Oak MCP Server
  slug: oak
modified: '2026-10-06'
name: Oak
nav: Providers
network: true
overview: 'Oak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Security, Identity Governance, and AI Agents.


  Oak''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oak/oak-2026-08-07T185841.png
security:
- kind: domain-security
  name: Oak Domain Security
  slug: oak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oak
tags:
- Company
- Identity
- Security
- Identity Governance
- AI Agents
- Identity and Access Management
- Cybersecurity
website: https://www.oak.id/
---
