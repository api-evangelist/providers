---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: HTTP REST API to interact with a Secoda workspace — CRUD over catalog resources (databases, schemas, tables, columns, dashboards, charts, collections, documents, glossary/terms, tags, custom propertie
  name: Secoda API
  slug: secoda-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/secoda/plans/secoda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secoda-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/secoda/rate-limits/secoda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secoda-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/secoda/terms/secoda-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/secoda-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/secoda/privacy/secoda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/secoda-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/secoda/compliance/secoda-compliance.yml
  title: ''
  type: Attestations
  url: compliance/secoda-compliance.yml
- group: other
  href: https://artifacts.apis.io/secoda/eligibility/secoda-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/secoda-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/secoda/ai-preferences/secoda-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/secoda-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/secoda/data-license/secoda-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/secoda-data-license.yml
- group: company
  title: ''
  type: Website
  url: https://secoda.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.secoda.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.secoda.co
- group: docs
  title: ''
  type: APIReference
  url: https://docs.secoda.co/api/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.secoda.co/api/reference/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.secoda.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.secoda.co/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.secoda.co/auth
- group: operate
  title: ''
  type: Support
  url: mailto:support@secoda.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.secoda.co/policies/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.secoda.co/policies/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.secoda.co/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secoda.co
- group: auth
  href: https://artifacts.apis.io/secoda/authentication/secoda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secoda-authentication.yml
- group: operate
  href: https://artifacts.apis.io/secoda/rate-limits/secoda-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secoda-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/secoda/conventions/secoda-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secoda-conventions.yml
- group: design
  href: https://artifacts.apis.io/secoda/errors/secoda-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secoda-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secoda/lifecycle/secoda-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secoda-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/secoda/lifecycle/secoda-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/secoda-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secoda/data-model/secoda-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secoda-data-model.yml
- group: design
  href: https://artifacts.apis.io/secoda/conformance/secoda-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secoda-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://docs.secoda.co/policies/security-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.secoda.co
- group: auth
  title: ''
  type: Security
  url: https://docs.secoda.co/policies/security-policy
- group: auth
  href: https://artifacts.apis.io/secoda/security/secoda-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secoda-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secoda/security/secoda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secoda-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/secoda/mcp/secoda-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/secoda-mcp.yml
- group: agent
  href: https://artifacts.apis.io/secoda/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/secoda/well-known/secoda-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secoda-well-known.yml
- group: agent
  href: https://artifacts.apis.io/secoda/llms/secoda-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secoda-llms.txt
created: '2026-07-17'
description: Secoda is an AI-powered data catalog, governance, and observability platform that acts as a metadata control plane for data teams. It unifies discovery, documentation, lineage, data-quality monitoring, and access governance across 70+ integrations (Snowflake, BigQuery, Databricks, dbt, Tableau, and more), and exposes a REST API plus a Model Context Protocol (MCP) server so agents and automation can search assets, run SQL, retrieve lineage, and manage users, tags, and metadata programmatically. Backed by Craft Ventures.
finops:
- has_sources: true
  method: derived
  name: Secoda Finops
  primary_unit: ''
  service_category: ''
  slug: secoda-finops
  template: true
image: https://cdn.prod.website-files.com/61ddd0b42c51f86c96e1e90e/683a14fafd2295179b0ab954_Open%20graph%20image.jpg
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 8 tools listed.
  name: Secoda MCP Server
  slug: secoda-mcp
modified: '2026-07-21'
name: Secoda
nav: Providers
network: true
overview: 'Secoda is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Data Catalog, Data Governance, and Metadata.


  Secoda''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 31 more developer resources.'
plans:
- name: Secoda Plans Pricing
  plan_count: 3
  slug: secoda-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 1
  name: Secoda Rate Limits
  slug: secoda-rate-limits
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 42.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.17
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 46.2
  provenance:
    conformance: derived
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/secoda/secoda-2026-09-02T154649.png
security:
- kind: authentication
  name: Secoda Authentication
  slug: secoda-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Secoda Domain Security
  slug: secoda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Secoda Vulnerability Disclosure
  slug: secoda-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Secoda Trust Center
  slug: secoda-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: Document data assets in Secoda
  slug: secoda-catalog-documentation
  url: https://artifacts.apis.io/secoda/skills/secoda-catalog-documentation.md
- name: Provision and manage Secoda users
  slug: secoda-user-provisioning
  url: https://artifacts.apis.io/secoda/skills/secoda-user-provisioning.md
slug: secoda
tags:
- Company
- Developer Tools
- Data Catalog
- Data Governance
- Metadata
- Data Lineage
- Data Quality
- Data Discovery
- Observability
- AI Agents
website: https://secoda.co
---
