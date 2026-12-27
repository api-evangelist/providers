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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sqldbm Agentic Access
  operation_count: 1
  slug: sqldbm-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: SQLDBM REST API for data modeling operations
  name: SqlDBM API
  slug: sqldbm-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/sqldbm/agentic-access/sqldbm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sqldbm-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sqldbm/rules/sqldbm-rules.yml
  title: ''
  type: Spectral
  url: rules/sqldbm-rules.yml
- group: design
  href: https://artifacts.apis.io/sqldbm/vocabulary/sqldbm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sqldbm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sqldbm/conformance/sqldbm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sqldbm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sqldbm/llms/sqldbm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sqldbm-llms.txt
- group: agent
  href: https://artifacts.apis.io/sqldbm/well-known/sqldbm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sqldbm-well-known.yml
- group: other
  href: https://artifacts.apis.io/sqldbm/hosts/sqldbm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sqldbm-hosts.yml
- group: other
  href: https://artifacts.apis.io/sqldbm/vendors/sqldbm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sqldbm-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sqldbm.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sqldbm.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sqldbm.com/
- group: auth
  title: ''
  type: Security
  url: https://sqldbm.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sqldbm.com/PrivacyPolicy.pdf
- group: commercial
  title: ''
  type: Pricing
  url: https://sqldbm.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://dashboard.sqldbm.com/Account/SignIn
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.sqldbm.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://sqldbm.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.sqldbm.com/reference/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sqldbm.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.sqldbm.com/reference/using-the-api
- group: auth
  href: https://artifacts.apis.io/sqldbm/security/sqldbm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sqldbm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sqldbm.com
created: '2026-12-22'
description: SqlDBM provides a cloud‑based data modeling platform that enables teams to design, visualize, and manage relational database schemas across major data warehouses such as Snowflake, Databricks, BigQuery, Azure Synapse, and Amazon Redshift. The service offers collaborative modeling, version control, AI‑assisted suggestions, and governance features like model validation and change impact analysis. It targets enterprise data architects, engineers, and analysts seeking a centralized, secure environment for building and maintaining robust data models at scale.
image: https://sqldbm.com/wp-content/themes/pl-sqldbm-gutenberg/assets/logos/Logo_Hulu_OnDark_Gray.svg
layout: provider
modified: '2026-12-22'
name: Sqldbm
nav: Providers
network: true
overview: 'Sqldbm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Data Modeling, Cloud Platform, Enterprise, Collaboration, and Data Governance.


  The Sqldbm catalog on APIs.io includes 1 Spectral governance ruleset.


  Sqldbm''s developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 15 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Sqldbm API Rules
  rule_count: 21
  severity_counts:
    error: 19
    hint: 0
    info: 1
    warn: 1
  slug: sqldbm-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 28.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sqldbm Domain Security
  slug: sqldbm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sqldbm
tags:
- Data Modeling
- Cloud Platform
- Enterprise
- Collaboration
- Data Governance
website: https://sqldbm.com
---
