---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for Plixer Scrutinizer flow analytics — run flow reports, manage alarms, tune detections, trigger packet captures, and work with Collections. Scrutinizer is deployed as a self-hosted applianc
  name: Plixer Scrutinizer REST API
  slug: plixer-scrutinizer-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.plixer.com/feed/
- group: auth
  href: https://artifacts.apis.io/plixer/security/plixer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plixer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.plixer.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.plixer.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plixer.com
- group: company
  title: ''
  type: Blog
  url: https://www.plixer.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.plixer.com/customers/support/open-case/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.plixer.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.plixer.com/demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.plixer.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.plixer.com/privacy
- group: agent
  href: https://artifacts.apis.io/plixer/mcp/plixer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plixer-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/plixer/plans/plixer-plans.yml
  title: ''
  type: Plans
  url: plans/plixer-plans.yml
- group: agent
  href: https://artifacts.apis.io/plixer/llms/plixer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plixer-llms.txt
- group: commercial
  href: https://artifacts.apis.io/plixer/terms/plixer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/plixer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/plixer/privacy/plixer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/plixer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/plixer/eligibility/plixer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/plixer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/plixer/ai-preferences/plixer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/plixer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/plixer/data-license/plixer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/plixer-data-license.yml
created: '2026-07-17'
description: Plixer is a network observability and defense company whose platform combines network flow (NetFlow/IPFIX) data with AI-driven analysis to help IT and security teams investigate incidents, detect threats, and optimize performance across on-premises, cloud, and zero-trust environments. Its products include Plixer One (unified observability), Plixer Scrutinizer (flow-first visibility with a native MCP server), FlowPro (threat detection), Replicator (NetFlow distribution), Machine Learning behavioral analytics, Endpoint Analytics, and an AI Assistant for natural-language queries grounded in flow data. Plixer Scrutinizer exposes a REST API and, as of Plixer 19.8, a native Model Context Protocol server. Backed by Battery Ventures.
image: https://www.plixer.com/favicon.ico
layout: provider
mcp_servers:
- description: Plixer ships a native Model Context Protocol (MCP) server as part of Plixer Scrutinizer / Plixer One, released in Plixer 19.8 and available to all Scrutinizer and Plixer One customers at no additional
  name: Plixer MCP Server
  slug: plixer-scrutinizer
modified: '2026-10-06'
name: Plixer
nav: Providers
network: true
overview: 'Plixer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Network Observability, Network Security, Network Detection and Response, and NetFlow.


  Plixer''s developer surface includes documentation, engineering blog, support, pricing, signup flow, and 14 more developer resources.'
plans:
- name: Plixer Plans
  plan_count: 3
  slug: plixer-plans
random_paper: 20
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 27.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.3
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 71.7
    operational_transparency: 0.0
  previous_composite: 27.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plixer/plixer-2026-09-02T151521.png
security:
- kind: domain-security
  name: Plixer Domain Security
  slug: plixer-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: plixer
tags:
- Company
- Network Observability
- Network Security
- Network Detection and Response
- NetFlow
- IPFIX
- Network Traffic Analysis
- Cybersecurity
website: https://www.plixer.com
---
