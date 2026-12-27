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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/superunit/plans/superunit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/superunit-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/superunit/security/superunit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superunit-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/superunit/llms/superunit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superunit-llms.txt
- group: other
  href: https://artifacts.apis.io/superunit/hosts/superunit-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/superunit-hosts.yml
- group: build
  href: https://artifacts.apis.io/superunit/integrations/superunit-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/superunit-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/superunit/vendors/superunit-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/superunit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/superunit/security/superunit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superunit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superunit.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.superunit.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.superunit.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superunit.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.superunit.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.superunit.com/privacy-policy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.superunit.com/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://www.superunit.com/privacy-policy
- group: other
  title: ''
  type: AITransparency
  url: https://www.superunit.com/why-did-superunit-call-me
coverage:
  checked: '2026-12-24'
  detail: Superunit's product and solution pages say orders can be sent 'by API' and results returned 'via webhook or portal', but the site, its llms.txt index and sitemap link no API documentation, developer portal or contract -- the API is offered to customers onboarded through a demo or the five-free-verifications trial.
  evidence:
  - status: 200
    url: https://www.superunit.com/products/employment-income
  - status: 200
    url: https://www.superunit.com/solutions/background-screening
  - status: 200
    url: https://www.superunit.com/llms.txt
  - status: 200
    url: https://www.superunit.com/sitemap.xml
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Superunit, Inc. (Y Combinator S24) runs AI voice, email and fax agents, led by its automated assistant Ava, that complete employment and income, DOT, reference, education and offer letter verifications plus medical canvassing and desktop investigations for background screening companies, mortgage lenders, tenant screeners and insurance SIU teams. Orders are submitted by API, bulk upload, the dashboard or the Accio Data, TazWorks and Encompass integrations, and results with call recordings and transcripts are returned via webhook or the client portal; the API itself is not publicly documented. Pricing is pay-for-results per completed verification.
layout: provider
modified: '2026-12-24'
name: Superunit
nav: Providers
network: true
overview: 'Superunit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Background Screening, Employment Verification, Income Verification, Mortgage Lending, and Tenant Screening.


  Superunit''s developer surface includes pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Superunit Plans Pricing
  plan_count: 4
  slug: superunit-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Superunit Rate Limits
  slug: superunit-rate-limits
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.33
      facet: regulatory
      mean: 16.6
      score: 25.5
      weight: 0.15
    base: 15.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superunit Domain Security
  slug: superunit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Superunit Trust Center
  slug: superunit-trust-center
  summary_line: trust center published
slug: superunit
tags:
- Background Screening
- Employment Verification
- Income Verification
- Mortgage Lending
- Tenant Screening
- Insurance
- Artificial Intelligence
- Voice Agents
website: https://www.superunit.com/
---
