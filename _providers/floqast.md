---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/floqast/plans/floqast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/floqast-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://floqast.com/
- group: build
  title: ''
  type: Integrations
  url: https://floqast.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://floqast.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://floqast.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.floqast.com/hc/en-us/requests/new
- group: start
  title: ''
  type: Login
  url: https://www.floqast.app/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.floqast.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floqast.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floqast.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FloQast
- group: auth
  href: https://artifacts.apis.io/floqast/security/floqast-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/floqast-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://floqast.com/trust-and-security
- group: auth
  href: https://artifacts.apis.io/floqast/security/floqast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floqast-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/floqast/terms/floqast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/floqast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/floqast/privacy/floqast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/floqast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/floqast/compliance/floqast-compliance.yml
  title: ''
  type: Attestations
  url: compliance/floqast-compliance.yml
- group: other
  href: https://artifacts.apis.io/floqast/eligibility/floqast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/floqast-eligibility.yml
created: '2026-07-17'
description: FloQast is an accounting transformation platform that automates the financial close, reconciliations, and record-to-report workflows while preserving audit compliance and human sign-off. Built by accountants for accountants, it offers month-end close management, AI-driven transaction matching and reconciliation, journal entry management, variance analysis, consolidation, and Connected Compliance for evidence collection, risk management, and controls testing. Its Transform line adds no-code AI agents for accounting workflows where every output is explainable and every decision logged. FloQast connects to ERPs including Workday, Oracle NetSuite, SAP, Sage Intacct, Xero, and QuickBooks, and serves 3,500+ companies. It is an early ISO 42001 adopter with SOC 2 Type II, ISO 27001, and ISO 27701 certifications. FloQast does not publish a public developer API; this profile catalogs its identity, integration, security, and compliance surface.
image: https://cdn.prod.website-files.com/67a1db1fd2f32256b80d22ff/6a1f73104285ab81a34cd2d4_Social%20Image.png
layout: provider
modified: '2026-07-19'
name: FloQast
nav: Providers
network: true
overview: 'FloQast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Financial Close, and Reconciliation.


  FloQast''s developer surface includes pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: FloQast Plans Pricing
  plan_count: 3
  slug: floqast-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 24.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.6
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 19.0
  previous_composite: 24.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/floqast/floqast-2026-07-25T214819.png
security:
- kind: domain-security
  name: FloQast Domain Security
  slug: floqast-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: FloQast Trust Center
  slug: floqast-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO 27001, ISO 27701, ISO 42001, Data Privacy Framework
slug: floqast
tags:
- Company
- Fintech
- Accounting
- Financial Close
- Reconciliation
- Record-to-Report
- Compliance
- Artificial Intelligence
- Software-as-a-Service
website: https://floqast.com/
---
