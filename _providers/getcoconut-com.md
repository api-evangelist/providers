---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self employed accounting software
  name: Coconut API
  slug: coconut-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/getcoconut-com/llms/getcoconut-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getcoconut-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getcoconut-com/well-known/getcoconut-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getcoconut-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/getcoconut-com/well-known/getcoconut-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getcoconut-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getcoconut-com/hosts/getcoconut-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getcoconut-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getcoconut-com/vendors/getcoconut-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getcoconut-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.getcoconut.com/
- group: auth
  href: https://artifacts.apis.io/getcoconut-com/security/getcoconut-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcoconut-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getcoconut.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getcoconut.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getcoconut.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.getcoconut.com/legal/security
- group: start
  title: ''
  type: SignUp
  url: https://web.getcoconut.com/signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getcoconut.com/
- group: operate
  title: ''
  type: Support
  url: https://help.getcoconut.com/en/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getcoconut.com/legal/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getcoconut
- group: commercial
  href: https://artifacts.apis.io/getcoconut-com/terms/getcoconut-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getcoconut-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getcoconut-com/privacy/getcoconut-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getcoconut-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getcoconut-com/eligibility/getcoconut-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getcoconut-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getcoconut-com/ai-preferences/getcoconut-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getcoconut-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getcoconut-com/data-license/getcoconut-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getcoconut-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: OpenAPI spec endpoints on https://api.getcoconut.com return HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://api.getcoconut.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Coconut provides a modern accounting and financial management platform for small and medium businesses, offering automated bookkeeping, invoicing, expense tracking, and real-time financial insights. The company integrates with banks, payment processors, and popular SaaS tools to streamline operations and reduce manual effort. Backed by Techstars and part of the VC portfolio, Coconut aims to simplify finance for entrepreneurs through a robust API-first approach.
image: https://cdn.prod.website-files.com/6069af2a39978132d0155fd7/68494e83812cad2671383511_OG%20Image.png
layout: provider
modified: '2026-10-29'
name: Coconut
nav: Providers
network: true
overview: 'Coconut is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, and Software-as-a-Service.


  Coconut''s developer surface includes documentation, pricing, signup flow, support, and 17 more developer resources.'
plans:
- name: Coconut Plans Pricing
  plan_count: 0
  slug: getcoconut-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Coconut Rate Limits
  slug: getcoconut-com-rate-limits
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 28
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getcoconut-com/getcoconut-com-2026-11-03T132658.png
security:
- kind: authentication
  name: Coconut Authentication
  slug: getcoconut-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Coconut Domain Security
  slug: getcoconut-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getcoconut-com
tags:
- Company
- Fintech
- Accounting
- Software-as-a-Service
website: https://www.getcoconut.com/
---
