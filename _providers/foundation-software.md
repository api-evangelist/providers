---
access_model:
  confidence: low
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
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/foundation-software/security/foundation-software-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/foundation-software-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/foundation-software/llms/foundation-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundation-software-llms.txt
- group: other
  href: https://artifacts.apis.io/foundation-software/hosts/foundation-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundation-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundation-software/vendors/foundation-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundation-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foundationsoft.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.foundationsoft.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foundationsoft.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foundationsoft.com/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.foundationsoft.com/
- group: auth
  href: https://artifacts.apis.io/foundation-software/security/foundation-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foundation-software-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foundation-software/security/foundation-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foundationsoft.com/
- group: commercial
  href: https://artifacts.apis.io/foundation-software/terms/foundation-software-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/foundation-software-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/foundation-software/privacy/foundation-software-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/foundation-software-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/foundation-software/eligibility/foundation-software-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/foundation-software-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/foundation-software/ai-preferences/foundation-software-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/foundation-software-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/foundation-software/data-license/foundation-software-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/foundation-software-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: No machine‑readable API specification (OpenAPI/GraphQL/etc.) was found on any discovered host; only HTML placeholder pages were returned.
  evidence:
  - status: 200
    url: https://developer.foundationsoft.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Foundation Software provides construction accounting software designed for contractors, offering job costing, payroll, invoicing, vendor payments, and financial reporting in a unified cloud-based system. The platform enables real-time visibility into project expenses, streamlines payroll processing, and supports CPA tools, helping construction businesses manage finances from anywhere.
image: https://www.foundationsoft.com/wp-content/uploads/2021/04/2nd-Section.jpg
layout: provider
modified: '2026-10-28'
name: Foundation
nav: Providers
network: true
overview: 'Foundation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Construction, Accounting, Software, Contractors, and ERP.


  Foundation''s developer surface includes support, pricing, documentation, and 14 more developer resources.'
plans:
- name: Foundation Plans Pricing
  plan_count: 0
  slug: foundation-software-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 17.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 26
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
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundation-software/foundation-software-2026-11-03T132309.png
security:
- kind: authentication
  name: Foundation Authentication
  slug: foundation-software-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Foundation Domain Security
  slug: foundation-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Foundation Vulnerability Disclosure
  slug: foundation-software-vulnerability-disclosure
  summary_line: no policy recorded
slug: foundation-software
tags:
- Construction
- Accounting
- Software
- Contractors
- ERP
website: https://www.foundationsoft.com/
---
