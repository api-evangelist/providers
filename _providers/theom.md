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
    mcp_server: platform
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.theom.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.theom.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theom.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theom.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theom.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/theom/security/theom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theom-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/theom/llms/theom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theom-llms.txt
- group: commercial
  href: https://artifacts.apis.io/theom/terms/theom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theom/privacy/theom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theom/eligibility/theom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theom-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/theom/data-license/theom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theom-data-license.yml
created: '2026-07-17'
description: Theom is a cloud Data & AI Operations Center that governs and secures enterprise data estates, providing automated data security, compliance, and safe generative-AI data activation across multi-cloud environments. Founded in December 2020 by former Cisco, Google, and Yahoo security practitioners (creators of Tetration Analytics), Theom detects active data breaches, maps real-time data lineage, analyzes identity-aware data usage and insider threats, and enforces data-usage policy agentlessly. Its product spans Theom Core (data security and lineage), Theom AI (GenAI leak prevention), and Theom Trust (real-time data contracts). Theom is backed by Wing Venture Capital, Ridge Ventures, Snowflake Ventures, Databricks Ventures, SentinelOne Ventures, and M12, and was named a Leader in the 2026 Forrester Wave for Sensitive Data Discovery and Classification. Theom is delivered as an enterprise platform; it does not publish a public developer API, SDKs, or API docs.
image: https://cdn.prod.website-files.com/6821231191ad22b28df21ebb/6821231191ad22b28df21f14_small_theom-favicon.png
layout: provider
mcp_servers:
- description: Remote MCP server at theom.ai over HTTP.
  name: Theom MCP Server
  slug: theom
modified: '2026-07-21'
name: Theom
nav: Providers
network: true
overview: 'Theom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Security, Data Governance, Compliance, and DSPM.


  Theom''s developer surface includes engineering blog, pricing, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theom/theom-2026-09-02T163452.png
security:
- kind: domain-security
  name: Theom Domain Security
  slug: theom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theom
tags:
- Company
- Data Security
- Data Governance
- Compliance
- DSPM
- Artificial Intelligence
- Cloud Security
- Privacy
website: https://www.theom.ai/
---
