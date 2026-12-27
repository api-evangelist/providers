---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.urbint.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.urbint.com/news/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.urbint.com/company
- group: operate
  title: ''
  type: Support
  url: https://customer.support.urbint.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/urbint
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.urbint.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.urbint.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/urbint/packages/urbint-packages.yml
  title: ''
  type: Packages
  url: packages/urbint-packages.yml
- group: design
  href: https://artifacts.apis.io/urbint/components/urbint-components.yml
  title: ''
  type: Components
  url: components/urbint-components.yml
- group: agent
  href: https://artifacts.apis.io/urbint/mcp/urbint-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urbint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/urbint/llms/urbint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urbint-llms.txt
- group: auth
  href: https://artifacts.apis.io/urbint/security/urbint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urbint-domain-security.yml
- group: design
  href: https://artifacts.apis.io/urbint/conformance/urbint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urbint-conformance.yml
- group: auth
  href: https://artifacts.apis.io/urbint/conformance/urbint-conformance.yml
  title: ''
  type: Compliance
  url: conformance/urbint-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/urbint/plans/urbint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/urbint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/urbint/rate-limits/urbint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/urbint-rate-limits.yml
created: '2026-09-02'
description: 'Urbint builds AI-powered operational resilience software for gas, electric and telecom utilities, predicting and preventing incidents before they happen across three product lines: Worker Safety, Damage Prevention (including a modern 811 locate-ticket management system), and Emergency Preparedness & Response / storm response. Its "Model of the World" fuses weather, topography, environmental, community and infrastructure data with a customer''s own work, asset and outage data to score the risk on individual jobs and locate tickets. Urbint raised venture funding from Energy Impact Partners, Piva Capital, Energize Ventures, Blue Bear Capital, National Grid Partners, Fifth Wall, Salesforce Ventures and S2G, acquired Opvantek, WRM Software, Competers and iRestore, and was itself acquired by Itron for $325M in a deal announced 6 October 2025. Urbint ships no public API program; its only public developer surface is a first-party npm design system, @urbint/cl, which bundles a local-stdio
  MCP server.'
image: https://5737483.fs1.hubspotusercontent-na1.net/hubfs/5737483/MJTW%20Assets/dev/logos/urbint-logo@2x.svg
layout: provider
mcp_servers:
- description: Urbint ships a real, first-party MCP server — but it serves the design system, not the product. It is bundled inside the @urbint/cl npm package as mcp-server/, built from TypeScript source, and run ov
  name: Urbint Component Library MCP Server
  slug: urbint-component-library-mcp-server
modified: '2026-10-06'
name: Urbint
nav: Providers
network: true
overview: 'Urbint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Utilities, Energy, Artificial Intelligence, and Machine Learning.


  Urbint''s developer surface includes engineering blog, support, and 14 more developer resources.'
plans:
- name: Urbint Plans Pricing
  plan_count: 0
  slug: urbint-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Urbint Rate Limits
  slug: urbint-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 13.2
      score: 10.0
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/urbint/urbint-2026-10-11T131533.png
security:
- kind: domain-security
  name: Urbint Domain Security
  slug: urbint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: urbint
tags:
- Company
- Utilities
- Energy
- Artificial Intelligence
- Machine Learning
- Worker Safety
- Risk Management
- Damage Prevention
- Infrastructure
- Geospatial
- Acquired
website: https://www.urbint.com/company
---
