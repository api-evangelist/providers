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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/vigilent/conformance/vigilent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vigilent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vigilent/llms/vigilent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vigilent-llms.txt
- group: agent
  href: https://artifacts.apis.io/vigilent/mcp/vigilent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vigilent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vigilent/well-known/vigilent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vigilent-well-known.yml
- group: other
  href: https://artifacts.apis.io/vigilent/hosts/vigilent-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vigilent-hosts.yml
- group: build
  href: https://artifacts.apis.io/vigilent/integrations/vigilent-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vigilent-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vigilent/vendors/vigilent-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vigilent-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.vigilent.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vigilent
- group: auth
  href: https://artifacts.apis.io/vigilent/security/vigilent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vigilent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vigilent.com/
- group: operate
  title: ''
  type: Support
  url: https://www.vigilent.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.vigilent.com/news-events
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vigilent.com/website-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vigilent.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vigilent
created: '2026-12-24'
description: Vigilent (Vigilent Corporation), headquartered in Oakland, California, delivers AI-driven software and services that optimize cooling in mission-critical facilities such as data centers and telecom sites, protecting thermal reliability, reducing energy use and freeing power capacity for IT workloads. Founded as Federspiel Controls in 2008 and later renamed, it serves colocation and hyperscale, enterprise, telecom and government customers. No public developer API is advertised on its website.
image: https://static.wixstatic.com/media/a359c0_aac120a5fcdf4f2faa3e17c9587a9df5%7Emv2.png/v1/fit/w_2500,h_1330,al_c/a359c0_aac120a5fcdf4f2faa3e17c9587a9df5%7Emv2.png
layout: provider
mcp_servers:
- description: 'Vigilent''s own llms.txt advertises a "Site MCP Endpoint" at https://www.vigilent.com/_api/mcp. It is the generic Wix Site Visitor Assistant that the Wix platform runs for vigilent.com: it exposes site'
  name: Vigilent Site MCP Server (Wix)
  slug: vigilent-site-mcp-server-wix
modified: '2026-12-24'
name: Vigilent
nav: Providers
network: true
overview: 'Vigilent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Cooling Optimization, Artificial Intelligence, and Machine Learning.


  Vigilent''s developer surface includes support, engineering blog, and 14 more developer resources.'
plans:
- name: Vigilent Plans Pricing
  plan_count: 0
  slug: vigilent-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Vigilent Rate Limits
  slug: vigilent-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 20.4
      score: 16.9
      weight: 0.15
    base: 12.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 70.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vigilent Domain Security
  slug: vigilent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vigilent
tags:
- Company
- Data Center
- Cooling Optimization
- Artificial Intelligence
- Machine Learning
- Energy Efficiency
- IoT
- Telecommunications
website: https://www.vigilent.com/
---
