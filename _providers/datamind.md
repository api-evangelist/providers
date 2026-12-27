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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/datamind/security/datamind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datamind-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datamind/plans/datamind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datamind-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://datamind.ge
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.unistream.cloud
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unistream.cloud
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unistream.cloud/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://datamind.ge/pricing
- group: start
  title: ''
  type: SignUp
  url: https://datamind.ge/get-started
- group: operate
  title: ''
  type: Support
  url: https://datamind.ge/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://datamind.ge/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://datamind.ge/privacy
- group: company
  title: ''
  type: Blog
  url: https://datamind.ge/blog
- group: operate
  href: https://artifacts.apis.io/datamind/changelog/datamind-changelog.yml
  title: Unistream release notes
  type: ChangeLog
  url: changelog/datamind-changelog.yml
- group: agent
  href: https://artifacts.apis.io/datamind/mcp/datamind-mcp.yml
  title: Unistream MCP server (Claude Desktop connector)
  type: MCPServer
  url: mcp/datamind-mcp.yml
- group: agent
  href: https://artifacts.apis.io/datamind/llms/datamind-llms.txt
  title: Unistream docs llms.txt
  type: LLMsTxt
  url: llms/datamind-llms.txt
- group: auth
  href: https://artifacts.apis.io/datamind/security/datamind-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/datamind-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datamind/terms/datamind-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datamind-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datamind/privacy/datamind-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datamind-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datamind/eligibility/datamind-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datamind-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datamind/ai-preferences/datamind-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datamind-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datamind/data-license/datamind-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datamind-data-license.yml
created: '2026-07-17'
description: DataMind is the company behind Unistream, an enterprise-grade data platform that simplifies complex data processing while adding agentic AI capabilities. Unistream unifies fragmented data across systems with 600+ pre-built connectors, automated data-lake and data-warehouse creation with schema detection, AI-powered ETL and transformation, and an integrated BI system with interactive dashboards, a browser-based SQL editor, and AI-driven query generation. Its agentic "AI Data Minds" run complex analysis and assisted data cleansing, and a built-in MCP server exposes read-only querying, schema exploration, and Mind interactions to agents such as Claude Desktop. Built on ClickHouse with high compression, it offers RBAC, multi-level encryption, a Zero Data Retention policy, GDPR compliance, a 99.9% SLA, and on-premise deployment. DataMind is backed by 500 Global and based in Georgia.
image: https://unistream.cloud/lovable-uploads/d61db35a-0411-48a6-9768-2d4a28f0e56c.png
layout: provider
mcp_servers:
- description: ''
  name: Unistream MCP server (Claude Desktop connector)
  slug: unistream
modified: '2026-07-18'
name: DataMind
nav: Providers
network: true
overview: 'DataMind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Analytics, ETL, and Business Intelligence.


  DataMind''s developer surface includes documentation, getting-started guide, pricing, signup flow, support, engineering blog, changelog, and 14 more developer resources.'
plans:
- name: DataMind Plans Pricing
  plan_count: 4
  slug: datamind-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 23.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.0
    operational_transparency: 14.3
  previous_composite: 22.9
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/datamind/datamind-2026-07-25T211344.png
security:
- kind: domain-security
  name: DataMind Domain Security
  slug: datamind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: datamind
tags:
- Company
- Data
- Analytics
- ETL
- Business Intelligence
- Data Integration
- Data Warehouse
- Artificial Intelligence
- Connectors
- Data Platform
website: https://datamind.ge
---
