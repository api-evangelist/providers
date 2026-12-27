---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Bauplan provides a serverless data platform with a developer API documented at the reference site.
  name: Bauplan API
  slug: bauplan-api-2
- baseURL: https://raw.githubusercontent.com
  baseurl_source: declared
  description: The Bauplanlabs API from Bauplan — 1 operation(s) for bauplanlabs.
  name: Bauplan Bauplanlabs API
  slug: bauplan-bauplanlabs-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/bauplan/plans/bauplan-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bauplan-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bauplan/rules/bauplan-rules.yml
  title: ''
  type: Spectral
  url: rules/bauplan-rules.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.bauplanlabs.com/
- group: auth
  href: https://artifacts.apis.io/bauplan/authentication/bauplan-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bauplan-authentication.yml
- group: design
  href: https://artifacts.apis.io/bauplan/conformance/bauplan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bauplan-conformance.yml
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/table_data_import.proto
  title: ''
  type: Protobuf
  url: grpc/table_data_import.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/table_create_plan.proto
  title: ''
  type: Protobuf
  url: grpc/table_create_plan.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/subscribe_logs.proto
  title: ''
  type: Protobuf
  url: grpc/subscribe_logs.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/service.proto
  title: ''
  type: Protobuf
  url: grpc/service.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/runner_events.proto
  title: ''
  type: Protobuf
  url: grpc/runner_events.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/runner_comm.proto
  title: ''
  type: Protobuf
  url: grpc/runner_comm.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/query_run.proto
  title: ''
  type: Protobuf
  url: grpc/query_run.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/push_runner_status.proto
  title: ''
  type: Protobuf
  url: grpc/push_runner_status.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/job_context.proto
  title: ''
  type: Protobuf
  url: grpc/job_context.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/get_jobs.proto
  title: ''
  type: Protobuf
  url: grpc/get_jobs.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/external_table_create.proto
  title: ''
  type: Protobuf
  url: grpc/external_table_create.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/common.proto
  title: ''
  type: Protobuf
  url: grpc/common.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/code_snapshot_run.proto
  title: ''
  type: Protobuf
  url: grpc/code_snapshot_run.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/code_snapshot_re_run.proto
  title: ''
  type: Protobuf
  url: grpc/code_snapshot_re_run.proto
- group: other
  href: https://artifacts.apis.io/bauplan/grpc/bauplan_info.proto
  title: ''
  type: Protobuf
  url: grpc/bauplan_info.proto
- group: agent
  href: https://artifacts.apis.io/bauplan/llms/bauplan-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bauplan-llms.txt
- group: other
  href: https://artifacts.apis.io/bauplan/hosts/bauplan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bauplan-hosts.yml
- group: other
  href: https://artifacts.apis.io/bauplan/vendors/bauplan-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bauplan-vendors.yml
- group: build
  href: https://artifacts.apis.io/bauplan/packages/bauplan-packages.yml
  title: ''
  type: SDKs
  url: packages/bauplan-packages.yml
- group: build
  href: https://artifacts.apis.io/bauplan/packages/bauplan-packages.yml
  title: ''
  type: Packages
  url: packages/bauplan-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bauplanlabs.com/terms-and-conditions-sandbox
- group: commercial
  title: ''
  type: Pricing
  url: https://bauplanlabs.com/pricing
- group: start
  title: ''
  type: Login
  url: https://accounts.bauplanlabs.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BauplanLabs
- group: operate
  title: ''
  type: ChangeLog
  url: https://bauplanlabs.com/releases
- group: company
  title: ''
  type: Blog
  url: https://bauplanlabs.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bauplanlabs.com/tutorial/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bauplanlabs.com/
- group: auth
  href: https://artifacts.apis.io/bauplan/security/bauplan-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bauplan-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bauplan/security/bauplan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bauplan-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bauplanlabs.com
- group: commercial
  href: https://artifacts.apis.io/bauplan/terms/bauplan-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bauplan-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bauplan/compliance/bauplan-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bauplan-compliance.yml
- group: other
  href: https://artifacts.apis.io/bauplan/eligibility/bauplan-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bauplan-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bauplan/ai-preferences/bauplan-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bauplan-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bauplan/data-license/bauplan-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bauplan-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bauplanlabs/bauplan-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bauplanlabs/skill-issues
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-09-27'
description: Bauplan provides a serverless data platform enabling AI agents to safely build, version, and deploy data pipelines directly on S3 using Python. It offers isolated execution, transactional guarantees, and atomic publishing, allowing developers to run AI‑generated code on production data without risk. The platform integrates with major warehouses and orchestration tools, delivering a versioned lakehouse experience for fast, reliable data engineering.
finops:
- has_sources: true
  method: derived
  name: Bauplan Finops
  primary_unit: ''
  service_category: ''
  slug: bauplan-finops
  template: true
image: https://cdn.prod.website-files.com/6815c48ebd95a588d14e383b/68c42ab94ffd08a4445ca1ea_open%20graph.jpg
layout: provider
modified: '2026-09-27'
name: Bauplan
nav: Providers
network: true
overview: 'Bauplan is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Bauplanlabs API, and 1 more. Tagged areas include Data Engineering, AI Agents, Serverless Platform, Data Pipeline, and Data Integration.


  The Bauplan catalog on APIs.io includes 1 Spectral governance ruleset.


  Bauplan''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 37 more developer resources.'
plans:
- name: Bauplan Plans Pricing
  plan_count: 3
  slug: bauplan-plans-pricing
- name: Bauplan Price Estimates
  plan_count: 0
  slug: bauplan-price-estimates
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Bauplan API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: bauplan-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 39.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 14.4
    developer_ergonomics: 48.1
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 39.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bauplan/bauplan-2026-10-11T101624.png
security:
- kind: authentication
  name: Bauplan Authentication
  slug: bauplan-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bauplan Domain Security
  slug: bauplan-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bauplan Trust Center
  slug: bauplan-trust-center
  summary_line: SOC 2
slug: bauplan
tags:
- Data Engineering
- AI Agents
- Serverless Platform
- Data Pipeline
- Data Integration
- Isolation and Rollback
website: https://bauplanlabs.com
---
