---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
  href: https://artifacts.apis.io/stampedtechnologies/plans/stampedtechnologies-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stampedtechnologies-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stampedtechnologies/lifecycle/stampedtechnologies-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stampedtechnologies-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stampedtechnologies/conformance/stampedtechnologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stampedtechnologies-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stampedtechnologies/llms/stampedtechnologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stampedtechnologies-llms.txt
- group: other
  href: https://artifacts.apis.io/stampedtechnologies/hosts/stampedtechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stampedtechnologies-hosts.yml
- group: build
  href: https://artifacts.apis.io/stampedtechnologies/integrations/stampedtechnologies-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stampedtechnologies-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stampedtechnologies/vendors/stampedtechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stampedtechnologies-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.stamped.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stamped.ai/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.stamped.ai/en/blog
- group: start
  title: ''
  type: Login
  url: https://app.stamped.ai/
- group: operate
  title: ''
  type: Support
  url: https://www.stamped.ai/en/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stamped.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.stamped.ai/en/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stamped.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stamped.ai/en/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stamped-technologies
- group: auth
  href: https://artifacts.apis.io/stampedtechnologies/security/stampedtechnologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/stampedtechnologies-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/stampedtechnologies/security/stampedtechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stampedtechnologies-domain-security.yml
created: '2026-12-22'
description: Stamped is a Quebec-based, online CPA accounting firm for small and medium-sized businesses across Canada, offering year-end financial statements, compilation, review and audit engagements, corporate tax returns (T2 and Quebec CO-17), tax planning and financial reporting, with published pricing and a client portal. It works with accounting tools such as QuickBooks Online, Xero, iFirm and Excel. The software side, Stamped Inc. (Les Technologies Stamped inc.), is a software development company incorporated in Quebec; the accounting practice operates as Stamped, Chartered Professional Accountant Inc.
image: https://stamped.ai/img/og/og.jpg
layout: provider
modified: '2026-12-24'
name: Stamped
nav: Providers
network: true
overview: 'Stamped is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Tax, Small Business, and Financial Statements.


  Stamped''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Stamped Plans Pricing
  plan_count: 3
  slug: stampedtechnologies-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 24.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: CA
      standard: pipeda
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stamped Domain Security
  slug: stampedtechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Stamped Trust Center
  slug: stampedtechnologies-trust-center
  summary_line: trust center published
slug: stampedtechnologies
tags:
- Company
- Accounting
- Tax
- Small Business
- Financial Statements
- Audit
- Canada
- Fintech
website: https://www.stamped.ai/
---
