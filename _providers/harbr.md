---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://harbrdata.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://harbrdata.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.harbrdata.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.harbrdata.com/v6/welcome
- group: company
  title: ''
  type: Blog
  url: https://www.harbrdata.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.harbrdata.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GoHarbr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harbrdata.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harbrdata.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/harbr/security/harbr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/harbr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/harbr/conformance/harbr-conformance.yml
  title: ''
  type: Compliance
  url: conformance/harbr-conformance.yml
- group: design
  href: https://artifacts.apis.io/harbr/conformance/harbr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/harbr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/harbr/security/harbr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbr-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/harbr/changelog/harbr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/harbr-changelog.yml
- group: agent
  href: https://artifacts.apis.io/harbr/llms/harbr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/harbr-llms.txt
- group: commercial
  href: https://artifacts.apis.io/harbr/terms/harbr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/harbr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/harbr/privacy/harbr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harbr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harbr/eligibility/harbr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/harbr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/harbr/ai-preferences/harbr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/harbr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/harbr/data-license/harbr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/harbr-data-license.yml
created: '2026-07-17'
description: Harbr is a white-label external data-sharing, exchange, and marketplace platform that lets organizations reveal, build, and manage a data ecosystem for external collaboration and commercial data distribution. The platform provides data discovery and cataloging, subscription-based access governance, secure data delivery to external environments and AI systems, and audit trails for compliance. It deploys across AWS, Azure, Google Cloud, and Databricks, and connects to Snowflake, BigQuery, Databricks, Looker, and Power BI. Harbr exposes REST APIs and event-driven webhooks for automating data exchanges, though the technical API reference is published in an invite-only Operator Documentation portal. Harbr is backed by Seedcamp.
image: https://harbrdata.com/wp-content/uploads/2026/05/Harbr-Logo.svg
layout: provider
modified: '2026-10-06'
name: Harbr
nav: Providers
network: true
overview: 'Harbr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Sharing, Data Marketplace, Data Exchange, and Data Governance.


  Harbr''s developer surface includes engineering blog, documentation, support, changelog, and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 23.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/harbr/harbr-2026-07-25T220707.png
security:
- kind: domain-security
  name: Harbr Domain Security
  slug: harbr-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Harbr Trust Center
  slug: harbr-trust-center
  summary_line: ISO 27001
slug: harbr
tags:
- Company
- Data Sharing
- Data Marketplace
- Data Exchange
- Data Governance
- Data Collaboration
- External Data
- Data Products
website: https://www.harbrdata.com
---
