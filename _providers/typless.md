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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL endpoint for Typless services
  name: Typless GraphQL API
  slug: typless-graphql-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/typless/changelog/typless-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/typless-changelog.yml
- group: agent
  href: https://artifacts.apis.io/typless/llms/typless-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/typless-llms.txt
- group: other
  href: https://artifacts.apis.io/typless/hosts/typless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/typless-hosts.yml
- group: other
  href: https://artifacts.apis.io/typless/vendors/typless-vendors.yml
  title: ''
  type: Vendors
  url: vendors/typless-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/typless
- group: auth
  href: https://artifacts.apis.io/typless/security/typless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/typless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://typless.com/
- group: docs
  title: ''
  type: Documentation
  url: https://typless.gitbook.io/typlessapi
- group: docs
  title: ''
  type: APIReference
  url: https://typless.gitbook.io/typlessapi
- group: company
  title: ''
  type: Blog
  url: https://typless.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://typless.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://typless.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/typless/terms/typless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/typless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/typless/privacy/typless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/typless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/typless/eligibility/typless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/typless-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/typless/data-license/typless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/typless-data-license.yml
created: '2026-10-27'
description: Typless provides an AI‑powered Intelligent Document Processing (IDP) platform that automates extraction of data from invoices, receipts, contracts and other documents. Leveraging machine learning, the service reads PDFs, images and scanned files to deliver structured line‑items, tables and key fields with high accuracy, integrating via a REST API into ERP and business applications. The platform offers continuous learning, plug‑and‑play integration, and a cloud‑based dashboard for workflow automation, targeting enterprises seeking to reduce manual data entry and improve operational efficiency.
image: https://typless.com/images/site/og-en.png
layout: provider
modified: '2026-10-27'
name: Typless
nav: Providers
network: true
overview: 'Typless is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Document Processing, Automation, and Intelligent Document Processing.


  Typless'' developer surface includes changelog, documentation, API reference, engineering blog, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/typless/typless-2026-11-03T145333.png
security:
- kind: domain-security
  name: Typless Domain Security
  slug: typless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: typless
tags:
- Company
- Artificial Intelligence
- Document Processing
- Automation
- Intelligent Document Processing
website: https://typless.com/
---
