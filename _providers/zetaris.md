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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Zetaris Agentic Access
  operation_count: 20
  slug: zetaris-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 2
apis:
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The Auth API from Zetaris, for auth.
  name: Zetaris Auth API
  slug: zetaris-auth-api
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The DataCatalog API from Zetaris, for datacatalog.
  name: Zetaris Data Catalog API
  slug: zetaris-datacatalog-api
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The DataMart API from Zetaris, for datamart.
  name: Zetaris Data Mart API
  slug: zetaris-datamart-api
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The DB Query API from Zetaris, for db query.
  name: Zetaris DB Query API
  slug: zetaris-db-query-api
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The LightningDatabase API from Zetaris, for lightningdatabase.
  name: Zetaris Lightning Database API
  slug: zetaris-lightningdatabase-api
- baseURL: https://api.saas.enterprise.zetaris.com
  baseurl_source: declared
  description: The Pipeline API from Zetaris, for pipeline.
  name: Zetaris Pipeline API
  slug: zetaris-pipeline-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/zetaris/agentic-access/zetaris-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zetaris-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zetaris/plans/zetaris-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zetaris-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zetaris/rules/zetaris-rules.yml
  title: ''
  type: Spectral
  url: rules/zetaris-rules.yml
- group: design
  href: https://artifacts.apis.io/zetaris/json-ld/zetaris-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zetaris-context.jsonld
- group: design
  href: https://artifacts.apis.io/zetaris/vocabulary/zetaris-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zetaris-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zetaris/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zetaris/data-model/zetaris-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zetaris-data-model.yml
- group: operate
  href: https://artifacts.apis.io/zetaris/changelog/zetaris-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zetaris-changelog.yml
- group: design
  href: https://artifacts.apis.io/zetaris/conventions/zetaris-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zetaris-conventions.yml
- group: design
  href: https://artifacts.apis.io/zetaris/lifecycle/zetaris-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zetaris-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zetaris/errors/zetaris-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zetaris-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zetaris/conformance/zetaris-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zetaris-conformance.yml
- group: other
  href: https://artifacts.apis.io/zetaris/overlays/zetaris-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zetaris-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/zetaris/hosts/zetaris-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zetaris-hosts.yml
- group: build
  href: https://artifacts.apis.io/zetaris/integrations/zetaris-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zetaris-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zetaris/vendors/zetaris-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zetaris-vendors.yml
- group: build
  href: https://artifacts.apis.io/zetaris/packages/zetaris-packages.yml
  title: ''
  type: SDKs
  url: packages/zetaris-packages.yml
- group: build
  href: https://artifacts.apis.io/zetaris/packages/zetaris-packages.yml
  title: ''
  type: Packages
  url: packages/zetaris-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://cloud.enterprise.zetaris.com/register
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.zetaris.com/
- group: auth
  href: https://artifacts.apis.io/zetaris/authentication/zetaris-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zetaris-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zetaris/security/zetaris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zetaris-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zetaris.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kbase.zetaris.com/knowledge
- group: start
  title: ''
  type: GettingStarted
  url: https://zetaris.github.io/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://www.zetaris.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.zetaris.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zetaris
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zetaris.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zetaris
- group: company
  title: ''
  type: About
  url: https://www.zetaris.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.zetaris.com/contact
created: '2026-12-02'
description: 'Zetaris is a Melbourne, Australia data and analytics company founded in 2013 by Vinay Samuel and Michael Cimino. It positions its platform as a data harness for AI: governed, real-time query access to enterprise data where it lives, without data movement, ETL or lock-in. Products include Zetaris Cloud, Zetaris Enterprise and AgentFlow, with a knowledge base covering connection guides for coding agents such as Claude, ChatGPT, Codex and Cursor, a RAG semantic layer and data security. Originally surfaced via the secondary-market harvest backlog (Nasdaq Private Market).'
image: https://www.zetaris.com/hubfs/raw_assets/public/zetaris-bold/images/logo/zetaris-logo-indigo.svg
json_schemas:
- name: ClonePipelineRelationRequest
  property_count: 4
  slug: zetaris-clone-pipeline-relation-request
- name: ImportPipelineRelationRequest
  property_count: 3
  slug: zetaris-import-pipeline-relation-request
- name: OpenSqlRequest
  property_count: 2
  slug: zetaris-open-sql-request
- name: OpenSqlResponse
  property_count: 6
  slug: zetaris-open-sql-response
- name: PageSqlResponse
  property_count: 5
  slug: zetaris-page-sql-response
- name: PipelineContainerInfo
  property_count: 4
  slug: zetaris-pipeline-container-info
jsonld:
- class_count: 53
  name: Zetaris Context
  property_count: 84
  slug: zetaris-context
layout: provider
modified: '2026-12-02'
name: Zetaris
nav: Providers
network: true
overview: 'Zetaris publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Auth API, Data Catalog API, Data Mart API, and 3 more. Tagged areas include Company, Data Virtualization, Data Analytics, Artificial Intelligence, and Data Lakehouse.


  The Zetaris catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zetaris'' developer surface includes changelog, signup flow, authentication, documentation, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Zetaris Plans Pricing
  plan_count: 3
  slug: zetaris-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Zetaris Rate Limits
  slug: zetaris-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Zetaris API Rules
  rule_count: 46
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 4
  slug: zetaris-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 15.1
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.18
  coverage:
    artifact_dirs: 27
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zetaris Authentication
  slug: zetaris-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Zetaris Domain Security
  slug: zetaris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: execute-a-pipeline-relation
  slug: zetaris-execute-a-pipeline-relation
  url: https://artifacts.apis.io/zetaris/skills/zetaris-execute-a-pipeline-relation.md
- name: explore-data-marts
  slug: zetaris-explore-data-marts
  url: https://artifacts.apis.io/zetaris/skills/zetaris-explore-data-marts.md
- name: run-a-paged-sql-query
  slug: zetaris-run-a-paged-sql-query
  url: https://artifacts.apis.io/zetaris/skills/zetaris-run-a-paged-sql-query.md
- name: tag-catalog-tables
  slug: zetaris-tag-catalog-tables
  url: https://artifacts.apis.io/zetaris/skills/zetaris-tag-catalog-tables.md
slug: zetaris
tags:
- Company
- Data Virtualization
- Data Analytics
- Artificial Intelligence
- Data Lakehouse
- Data Governance
- Query Federation
website: https://www.zetaris.com/
---
