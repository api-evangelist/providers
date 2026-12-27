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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SalesViewer® Agentic Access
  operation_count: 2
  slug: salesviewer-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 2
apis:
- description: SalesViewer API provides access to visitor session data.
  name: SalesViewer API
  slug: salesviewer-api
- description: SalesViewer API is a simple API allowing consumers to sessions and website interactions of their website.
  name: SalesViewer® Salesviewer Api.Swagger API
  slug: salesviewer-salesviewer-api-swagger-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/salesviewer/data-model/salesviewer-data-model.yml
  title: ''
  type: DataModel
  url: data-model/salesviewer-data-model.yml
- group: design
  href: https://artifacts.apis.io/salesviewer/errors/salesviewer-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/salesviewer-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/salesviewer/agentic-access/salesviewer-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/salesviewer-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/salesviewer/plans/salesviewer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salesviewer-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/salesviewer/rules/salesviewer-rules.yml
  title: ''
  type: Spectral
  url: rules/salesviewer-rules.yml
- group: design
  href: https://artifacts.apis.io/salesviewer/vocabulary/salesviewer-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/salesviewer-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/salesviewer/conformance/salesviewer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/salesviewer-conformance.yml
- group: other
  href: https://artifacts.apis.io/salesviewer/hosts/salesviewer-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salesviewer-hosts.yml
- group: build
  href: https://artifacts.apis.io/salesviewer/packages/salesviewer-packages.yml
  title: ''
  type: SDKs
  url: packages/salesviewer-packages.yml
- group: build
  href: https://artifacts.apis.io/salesviewer/packages/salesviewer-packages.yml
  title: ''
  type: Packages
  url: packages/salesviewer-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.salesviewer.com/en/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.salesviewer.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salesviewer.com/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.salesviewer.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SalesViewer
- group: auth
  href: https://artifacts.apis.io/salesviewer/authentication/salesviewer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/salesviewer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/salesviewer/security/salesviewer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salesviewer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salesviewer.com/
created: '2026-11-16'
description: SalesViewer® provides a service that identifies anonymous website visitors and supplies their company information to B2B teams for lead generation and new customer acquisition. The platform claims to be 100% GDPR‑ and CCPA‑compliant and offers a 14‑day free trial without a credit card. It is marketed to market leaders, international brands, and small‑ to mid‑size businesses seeking to turn website traffic into sales opportunities.
image: https://www.salesviewer.com/wp-content/uploads/2022/06/sv_office_2-scaled.jpg
layout: provider
modified: '2026-11-16'
name: SalesViewer®
nav: Providers
network: true
overview: 'SalesViewer® publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network, including Salesviewer Api.Swagger API, and 1 more. Tagged areas include Lead Generation and B2B Sales.


  The SalesViewer® catalog on APIs.io includes 1 Spectral governance ruleset.


  SalesViewer®''s developer surface includes support, pricing, authentication, and 15 more developer resources.'
plans:
- name: SalesViewer® Plans Pricing
  plan_count: 3
  slug: salesviewer-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: SalesViewer® API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: salesviewer-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 29.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 42.7
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SalesViewer® Authentication
  slug: salesviewer-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: SalesViewer® Domain Security
  slug: salesviewer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salesviewer
tags:
- Lead Generation
- B2B Sales
website: https://salesviewer.com/
---
