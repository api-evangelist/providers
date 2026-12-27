---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://ingest.ryft.io
  baseurl_source: declared
  description: Push query-execution telemetry to Ryft.
  name: Ryft Ingest API
  slug: ryft-ingest-api
artifact_total: 7
collections:
- collection_type: open
  name: Ryft Ingest API
  slug: open-ryft-ingest-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ryft.io/blog/rss.xml
- group: other
  title: Cyera
  type: ParentCompany
  url: https://apis.io/providers/cyera/
- group: auth
  href: https://artifacts.apis.io/ryft/security/ryft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ryft.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ryft.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ryft.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ryft.io/integrations/custom-engine
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ryft.io/introduction
- group: company
  title: ''
  type: Blog
  url: https://www.ryft.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.ryft.io/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ryft.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ryft.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.ryft.io/
- group: auth
  href: https://artifacts.apis.io/ryft/authentication/ryft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ryft-authentication.yml
- group: agent
  href: https://artifacts.apis.io/ryft/mcp/ryft-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ryft-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ryft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/ryft/llms/ryft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ryft-llms.txt
- group: agent
  href: https://artifacts.apis.io/ryft/well-known/ryft-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ryft-well-known.yml
- group: design
  href: https://artifacts.apis.io/ryft/conventions/ryft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ryft-conventions.yml
- group: design
  href: https://artifacts.apis.io/ryft/conformance/ryft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ryft-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.ryft.io/administration/security-and-privacy
- group: other
  href: https://artifacts.apis.io/ryft/overlays/ryft-ingest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ryft-ingest-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/ryft/terms/ryft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ryft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ryft/privacy/ryft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ryft-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ryft/compliance/ryft-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ryft-compliance.yml
- group: other
  href: https://artifacts.apis.io/ryft/eligibility/ryft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ryft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ryft/ai-preferences/ryft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ryft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ryft/data-license/ryft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ryft-data-license.yml
created: '2026-07-17'
description: Ryft is the intelligent Apache Iceberg management platform - a data lakehouse optimization layer that continuously monitors, manages, and optimizes Iceberg tables across query engines and clouds. It provides automated table compaction, snapshot and data lifecycle management, orphan-file and compliance cleanup (GDPR/CCPA), an Asset and Query Explorer, and usage-based self-tuning that reduces lakehouse TCO and speeds up queries. Ryft integrates with AWS (Athena, Glue, Redshift, S3 Tables), Google Cloud/BigLake, Azure, Microsoft OneLake, Databricks, Snowflake, Starburst, Trino, StarRocks, and any Iceberg REST Catalog. For engines it does not natively support, the Ryft Ingest API accepts query telemetry directly, and the Ryft MCP server enriches AI agents with live lakehouse context. Backed by Bessemer Venture Partners and Index Ventures; acquired by Cyera in 2026.
image: https://cdn.ryft.io/static/assets/icon_full_new.png
layout: provider
mcp_servers:
- description: 'Ryft MCP is a Model Context Protocol server that enriches AI agents with full lakehouse context - table metadata, query history, and domain knowledge - so agents can write accurate queries and answer '
  name: Ryft MCP Server
  slug: ryft
modified: '2026-10-06'
name: Ryft
nav: Providers
network: true
overview: 'Ryft publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Ingest API. Tagged areas include Company, Data, Data Lake, Lakehouse, and Apache Iceberg.


  The Ryft catalog on APIs.io includes 1 Spectral governance ruleset.


  Ryft''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, authentication, and 21 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Ryft API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: ryft-rules
score:
  band: developing
  composite: 47.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 47.9
    contract_governance: 31.8
    contract_quality: 58.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 47.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ryft/ryft-2026-08-17T081702.png
security:
- kind: authentication
  name: Ryft Authentication
  slug: ryft-authentication
  summary_line: apiKey/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Ryft Domain Security
  slug: ryft-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: Push query data to Ryft
  slug: ryft-push-query-data
  url: https://artifacts.apis.io/ryft/skills/ryft-push-query-data.md
slug: ryft
tags:
- Company
- Data
- Data Lake
- Lakehouse
- Apache Iceberg
- Data Management
- Analytics
- Query Optimization
- Artificial Intelligence
- MCP
website: https://www.ryft.io/
---
