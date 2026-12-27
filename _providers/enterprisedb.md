---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: EDB Agentic Access
  operation_count: 2
  slug: enterprisedb-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: The utility API from EDB — 2 operation(s) for utility.
  name: EDB Utility API
  phrasing_intents:
  - id: diagnose
    intent: Get barman diagnose information
    question: Is barman configured correctly for my Postgres backups?
  - id: status
    intent: Check the Postgres Backup API App status
    question: Is the Postgres Backup API App up and running?
  phrasing_ops: 2
  slug: enterprisedb-utility-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/enterprisedb/plans/enterprisedb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/enterprisedb-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.enterprisedb.com/blog/rss.xml
- group: agent
  href: https://artifacts.apis.io/enterprisedb/agentic-access/enterprisedb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enterprisedb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/enterprisedb/rules/enterprisedb-rules.yml
  title: ''
  type: Spectral
  url: rules/enterprisedb-rules.yml
- group: design
  href: https://artifacts.apis.io/enterprisedb/json-ld/enterprisedb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/enterprisedb-context.jsonld
- group: design
  href: https://artifacts.apis.io/enterprisedb/vocabulary/enterprisedb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enterprisedb-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/enterprisedb/data-model/enterprisedb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/enterprisedb-data-model.yml
- group: operate
  href: https://artifacts.apis.io/enterprisedb/changelog/enterprisedb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/enterprisedb-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.enterprisedb.com/
- group: auth
  href: https://artifacts.apis.io/enterprisedb/security/enterprisedb-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/enterprisedb-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/enterprisedb/errors/enterprisedb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enterprisedb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enterprisedb/conformance/enterprisedb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enterprisedb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enterprisedb/llms/enterprisedb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enterprisedb-llms.txt
- group: auth
  href: https://artifacts.apis.io/enterprisedb/well-known/enterprisedb-training-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enterprisedb-training-security.txt
- group: auth
  href: https://artifacts.apis.io/enterprisedb/well-known/enterprisedb-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enterprisedb-status-security.txt
- group: auth
  href: https://artifacts.apis.io/enterprisedb/well-known/enterprisedb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enterprisedb-security.txt
- group: auth
  href: https://artifacts.apis.io/enterprisedb/well-known/enterprisedb-enterprisedb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enterprisedb-enterprisedb-security.txt
- group: agent
  href: https://artifacts.apis.io/enterprisedb/well-known/enterprisedb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enterprisedb-well-known.yml
- group: other
  href: https://artifacts.apis.io/enterprisedb/hosts/enterprisedb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enterprisedb-hosts.yml
- group: other
  href: https://artifacts.apis.io/enterprisedb/vendors/enterprisedb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enterprisedb-vendors.yml
- group: build
  href: https://artifacts.apis.io/enterprisedb/packages/enterprisedb-packages.yml
  title: ''
  type: SDKs
  url: packages/enterprisedb-packages.yml
- group: build
  href: https://artifacts.apis.io/enterprisedb/packages/enterprisedb-packages.yml
  title: ''
  type: Packages
  url: packages/enterprisedb-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enterprisedb.com/terms-use
- group: operate
  title: ''
  type: Support
  url: https://www.enterprisedb.com/services/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.enterprisedb.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enterprisedb.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enterprisedb.com/products/plans-comparison
- group: start
  title: ''
  type: Login
  url: https://www.enterprisedb.com/accounts/login
- group: other
  title: ''
  type: Leadership
  url: https://www.enterprisedb.com/company/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.enterprisedb.com/docs/repos/getting_started/get_your_token
- group: auth
  href: https://artifacts.apis.io/enterprisedb/security/enterprisedb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/enterprisedb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/enterprisedb/security/enterprisedb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enterprisedb-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enterprisedb/security/enterprisedb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enterprisedb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enterprisedb.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.enterprisedb.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.enterprisedb.com/blog
- group: commercial
  href: https://artifacts.apis.io/enterprisedb/terms/enterprisedb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enterprisedb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enterprisedb/privacy/enterprisedb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enterprisedb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enterprisedb/eligibility/enterprisedb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enterprisedb-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enterprisedb/ai-preferences/enterprisedb-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enterprisedb-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/enterprisedb/edb-agent-skills
created: '2026-10-03'
description: EnterpriseDB (EDB) provides enterprise-class PostgreSQL solutions, including the EDB Postgres Platform, advanced management tools, and support services. The company helps organizations deploy, manage, and scale PostgreSQL databases on-premises, in the cloud, and in hybrid environments, offering features like high availability, performance optimization, and AI-driven analytics. EDB’s portfolio includes EDB Postgres Advanced Server, EDB Postgres Distributed, and cloud-native offerings, catering to enterprises seeking robust, open-source database solutions with enterprise-grade support and tooling.
finops:
- has_sources: true
  method: derived
  name: EDB Finops
  primary_unit: ''
  service_category: ''
  slug: enterprisedb-finops
  template: true
image: https://enterprisedb.com/sites/default/files/2025-06/edb-logo-2025_default-og-image.jpg
json_schemas:
- name: DiagnoseOutput
  property_count: 2
  slug: enterprisedb-diagnose-output
jsonld:
- class_count: 9
  name: Enterprisedb Context
  property_count: 150
  slug: enterprisedb-context
layout: provider
modified: '2026-10-06'
name: EDB
nav: Providers
network: true
overview: 'EDB publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Utility API. Tagged areas include Company, Database, PostgreSQL, Enterprise, and Open Source.


  The EDB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EDB''s developer surface includes changelog, support, pricing, getting-started guide, documentation, engineering blog, and 35 more developer resources.'
plans:
- name: EDB Plans Pricing
  plan_count: 0
  slug: enterprisedb-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: EDB API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: enterprisedb-rules
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 49.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.63
  coverage:
    artifact_dirs: 29
    catalog_earned: 54.2
    catalog_earned_first_party: 0.0
    catalog_gap: 60.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 53.5
    developer_ergonomics: 41.2
    discoverability: 76.8
    operational_transparency: 38.1
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/enterprisedb/enterprisedb-2026-10-11T104218.png
security:
- kind: domain-security
  name: EDB Domain Security
  slug: enterprisedb-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EDB Vulnerability Disclosure
  slug: enterprisedb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: EDB Trust Center
  slug: enterprisedb-trust-center
  summary_line: SOC 2, GDPR, CSA STAR
slug: enterprisedb
tags:
- Company
- Database
- PostgreSQL
- Enterprise
- Open Source
website: https://www.enterprisedb.com
---
