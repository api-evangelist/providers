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
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://reactordata.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://reactordata.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://reactordata.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://reactordata.com/pricing
- group: build
  title: ''
  type: Integrations
  url: https://reactordata.com/integrations
- group: company
  title: ''
  type: Blog
  url: https://reactordata.com/resources-library/articles
- group: operate
  title: ''
  type: Support
  url: https://reactordata.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://reactordata.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reactordata.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reactordata.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundcommerce
- group: operate
  title: ''
  type: ChangeLog
  url: https://reactordata.com/docs/release-notes
- group: agent
  href: https://artifacts.apis.io/soundcommerce/llms/soundcommerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundcommerce-llms.txt
- group: agent
  href: https://artifacts.apis.io/soundcommerce/mcp/soundcommerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soundcommerce-mcp.yml
- group: auth
  href: https://artifacts.apis.io/soundcommerce/security/soundcommerce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/soundcommerce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soundcommerce/security/soundcommerce-trust-center.yml
  title: ''
  type: Compliance
  url: security/soundcommerce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/soundcommerce/security/soundcommerce-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/soundcommerce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soundcommerce/security/soundcommerce-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soundcommerce-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soundcommerce/security/soundcommerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundcommerce-domain-security.yml
- group: design
  href: https://artifacts.apis.io/soundcommerce/conformance/soundcommerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundcommerce-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/soundcommerce/terms/soundcommerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/soundcommerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/soundcommerce/privacy/soundcommerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soundcommerce-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/soundcommerce/eligibility/soundcommerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/soundcommerce-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/soundcommerce/data-license/soundcommerce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/soundcommerce-data-license.yml
created: '2026-07-17'
description: SoundCommerce is the retail-data company whose platform is now Reactor (reactordata.com), an intelligent data platform for modern commerce brands. Reactor connects 100+ commerce, marketing, ads, support, and fulfillment systems to cloud warehouses (Snowflake, BigQuery, Databricks, AWS, Apache Iceberg) and AI vector stores, preserving every raw record immutably for replay, resolving shared entity identity at ingest, and shipping versioned, governed data products directly into the customer's own warehouse. It exposes those governed data products to Claude and other MCP-compatible AI agents through the Reactor MCP connector, and includes Electron AI, an agentic teammate that writes mappings and suggests joins. Founded 2023 out of SoundCommerce; acquired by Stelao in 2026.
image: https://reactordata.com/logo/reactor_black.svg
layout: provider
mcp_servers:
- description: Reactor (SoundCommerce) publishes the "Reactor MCP connector", a Model Context Protocol surface that exposes the customer's versioned, lineage-tracked, governed data products to Claude and other MCP-c
  name: SoundCommerce MCP Server
  slug: reactor
modified: '2026-07-21'
name: SoundCommerce
nav: Providers
network: true
overview: 'SoundCommerce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Data, Data Platform, and ETL.


  SoundCommerce''s developer surface includes documentation, pricing, engineering blog, support, signup flow, changelog, and 18 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 28.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.0
    operational_transparency: 28.6
  previous_composite: 31.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soundcommerce/soundcommerce-2026-09-02T160242.png
security:
- kind: domain-security
  name: SoundCommerce Domain Security
  slug: soundcommerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SoundCommerce Vulnerability Disclosure
  slug: soundcommerce-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: SoundCommerce Trust Center
  slug: soundcommerce-trust-center
  summary_line: SOC 2 Type II
slug: soundcommerce
tags:
- Company
- Enterprise
- Data
- Data Platform
- ETL
- Data Warehouse
- Retail
- Commerce
- AI Agents
- MCP
website: https://reactordata.com/
---
