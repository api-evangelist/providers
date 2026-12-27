---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/findanomaly-ai/plans/findanomaly-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findanomaly-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.findanomaly.ai/security
- group: agent
  href: https://artifacts.apis.io/findanomaly-ai/llms/findanomaly-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findanomaly-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/findanomaly-ai/mcp/findanomaly-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/findanomaly-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/findanomaly-ai/hosts/findanomaly-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findanomaly-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/findanomaly-ai/vendors/findanomaly-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findanomaly-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findanomaly.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.findanomaly.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findanomaly.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findanomaly.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.findanomaly.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.findanomaly.ai/
- group: auth
  href: https://artifacts.apis.io/findanomaly-ai/security/findanomaly-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/findanomaly-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/findanomaly-ai/security/findanomaly-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/findanomaly-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/findanomaly-ai/security/findanomaly-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findanomaly-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findanomaly.ai/
coverage:
  checked: '2026-11-08'
  detail: OpenAPI spec URLs return HTML SPA pages instead of machine-readable JSON/YAML.
  evidence:
  - status: 200
    url: https://app.findanomaly.ai/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Anomaly AI provides an AI-powered data analyst platform that helps users analyze large datasets and spreadsheets. It supports Excel, CSV, Google Analytics, BigQuery, and other data sources, generating insights, dashboards, and reports that are traceable and verifiable. The service aims to automate business reporting, marketing analytics, and data-driven decision making for enterprises and analysts.
image: https://www.findanomaly.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.findanomaly.ai requiring OAuth.
  name: Anomaly AI MCP Server
  slug: findanomaly-ai-mcp-yml
modified: '2026-11-08'
name: Anomaly AI
nav: Providers
network: true
overview: 'Anomaly AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Analytics, Business Intelligence, Automation, and Software-as-a-Service.


  Anomaly AI''s developer surface includes pricing, engineering blog, documentation, and 13 more developer resources.'
plans:
- name: Anomaly AI Plans Pricing
  plan_count: 4
  slug: findanomaly-ai-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 20.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.83
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 21.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Anomaly AI Domain Security
  slug: findanomaly-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Anomaly AI Vulnerability Disclosure
  slug: findanomaly-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Anomaly AI Trust Center
  slug: findanomaly-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR
slug: findanomaly-ai
tags:
- Artificial Intelligence
- Data Analytics
- Business Intelligence
- Automation
- Software-as-a-Service
- Company
website: https://findanomaly.ai/
---
