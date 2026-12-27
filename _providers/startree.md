---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 26.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: StarTree Agentic Access
  operation_count: 1
  slug: startree-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://broker.pinot.celpxu.cp.s7e.startree.cloud
  baseurl_source: declared
  description: The Query API API from StarTree — 1 operation(s) for query api.
  name: StarTree Query API
  phrasing_intents:
  - id: executeQuery
    intent: Run a SQL query on StarTree Cloud
    question: How do I run a SQL query against my StarTree Cloud workspace?
  phrasing_ops: 1
  slug: startree-query-api-api
artifact_total: 11
collections:
- collection_type: open
  name: StarTree Cloud Query Query API API
  slug: open-startree-query-api-api
common:
- group: commercial
  href: https://artifacts.apis.io/startree/plans/startree-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/startree-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://startree.ai/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://startree.ai/feed/
- group: other
  href: https://artifacts.apis.io/startree/overlays/startree-query-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/startree-query-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.startree.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.startree.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.startree.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.startree.ai/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.startree.ai/
- group: company
  title: ''
  type: Blog
  url: https://startree.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/startreedata
- group: commercial
  title: ''
  type: Pricing
  url: https://startree.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://startree.ai/trial/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://startree.ai/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://startree.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://startree.statuspage.io
- group: agent
  href: https://artifacts.apis.io/startree/llms/startree-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/startree-llms.txt
- group: build
  href: https://artifacts.apis.io/startree/packages/startree-packages.yml
  title: ''
  type: Packages
  url: packages/startree-packages.yml
- group: build
  href: https://artifacts.apis.io/startree/packages/startree-packages.yml
  title: ''
  type: SDKs
  url: packages/startree-packages.yml
- group: agent
  href: https://artifacts.apis.io/startree/mcp/startree-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/startree-mcp.yml
- group: agent
  href: https://artifacts.apis.io/startree/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/startree/conventions/startree-conventions.yml
  title: ''
  type: Conventions
  url: conventions/startree-conventions.yml
- group: design
  href: https://artifacts.apis.io/startree/lifecycle/startree-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/startree-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/startree/changelog/startree-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/startree-changelog.yml
- group: design
  href: https://artifacts.apis.io/startree/conformance/startree-conformance.yml
  title: ''
  type: Conformance
  url: conformance/startree-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://startree.ai/
- group: agent
  href: https://artifacts.apis.io/startree/agentic-access/startree-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/startree-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/startree/security/startree-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/startree-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://startree.ai/responsible-disclosure/
- group: auth
  href: https://artifacts.apis.io/startree/security/startree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/startree-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/startree/authentication/startree-authentication.yml
  title: ''
  type: Authentication
  url: authentication/startree-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://startree.ai/
- group: commercial
  href: https://artifacts.apis.io/startree/terms/startree-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/startree-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/startree/privacy/startree-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/startree-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/startree/compliance/startree-compliance.yml
  title: ''
  type: Attestations
  url: compliance/startree-compliance.yml
- group: other
  href: https://artifacts.apis.io/startree/eligibility/startree-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/startree-eligibility.yml
created: '2026-07-17'
description: StarTree is a real-time analytics platform built on Apache Pinot, the open-source OLAP database for user-facing and agent-facing analytics. StarTree Cloud is the fully managed, enterprise-grade service — sub-second queries at high concurrency, streaming and batch ingestion up to millions of events per second, scalable upserts, in-place queries on Apache Iceberg tables, and ThirdEye anomaly detection. It ships enterprise security (RBAC, SSO, encryption, SOC 2 / ISO 27001 / HIPAA) with SaaS, BYOC, and BYOK deployment options, and exposes Controller, Broker, and Query REST APIs plus an official MCP server for agents.
finops:
- has_sources: true
  method: derived
  name: StarTree Finops
  primary_unit: production vcpu per hour
  service_category: ''
  slug: startree-finops
  template: false
image: https://startree.ai/favicon.ico
layout: provider
mcp_servers:
- description: Official StarTree MCP server for Apache Pinot. Lets an agent list tables, segments, and schema info and execute read-only SQL queries against a Pinot / StarTree Cloud cluster.
  name: StarTree MCP Server
  slug: mcp-pinot
modified: '2026-10-06'
name: StarTree
nav: Providers
network: true
overview: 'StarTree publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Query API. Tagged areas include Company, Data, Analytics, Real-Time Analytics, and OLAP.


  The StarTree catalog on APIs.io includes 1 Spectral governance ruleset.


  StarTree''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 29 more developer resources.'
plans:
- name: StarTree Plans Pricing
  plan_count: 3
  slug: startree-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: StarTree API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: startree-rules
score:
  band: strong
  composite: 59.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.47
  coverage:
    artifact_dirs: 32
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 52.0
    developer_ergonomics: 48.3
    discoverability: 71.7
    operational_transparency: 42.9
  previous_composite: 59.5
  provenance:
    agentic_access: derived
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
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/startree/startree-2026-08-17T082113.png
security:
- kind: authentication
  name: StarTree Authentication
  slug: startree-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StarTree Domain Security
  slug: startree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: StarTree Vulnerability Disclosure
  slug: startree-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: Run a SQL query on StarTree Cloud
  slug: startree-run-sql-query
  url: https://artifacts.apis.io/startree/skills/startree-run-sql-query.md
slug: startree
tags:
- Company
- Data
- Analytics
- Real-Time Analytics
- OLAP
- Apache Pinot
- Streaming
- Database
website: https://startree.ai/
---
