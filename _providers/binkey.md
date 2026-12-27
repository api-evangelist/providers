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
- description: API documentation for Binkey's payment platform, enabling FSA/HSA claim filing at checkout.
  name: Binkey API
  slug: binkey-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/binkey/conformance/binkey-conformance.yml
  title: ''
  type: Conformance
  url: conformance/binkey-conformance.yml
- group: auth
  href: https://artifacts.apis.io/binkey/well-known/binkey-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/binkey-status-security.txt
- group: agent
  href: https://artifacts.apis.io/binkey/well-known/binkey-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/binkey-well-known.yml
- group: other
  href: https://artifacts.apis.io/binkey/hosts/binkey-hosts.yml
  title: ''
  type: Hosts
  url: hosts/binkey-hosts.yml
- group: other
  href: https://artifacts.apis.io/binkey/vendors/binkey-vendors.yml
  title: ''
  type: Vendors
  url: vendors/binkey-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.binkey.com/terms-of-service.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.binkey.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.binkey.com/privacy-policy.html
- group: auth
  href: https://artifacts.apis.io/binkey/security/binkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/binkey-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.binkey.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.binkey.com/api-documentation.html
- group: company
  title: ''
  type: Blog
  url: https://www.binkey.com/blog/
- group: commercial
  href: https://artifacts.apis.io/binkey/terms/binkey-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/binkey-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/binkey/privacy/binkey-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/binkey-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/binkey/eligibility/binkey-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/binkey-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/binkey/ai-preferences/binkey-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/binkey-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/binkey/data-license/binkey-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/binkey-data-license.yml
coverage:
  checked: '2026-09-28'
  detail: Docs endpoint redirects to a login page requiring partner credentials.
  evidence:
  - status: 302
    url: https://docs.binkey.com/openapi.json
  reason: partner-login
  state: gated
created: '2026-09-28'
description: Binkey enables loyalty programs to seamlessly add FSA and HSA claims filing to the customer experience, allowing merchants to accept pre‑tax health benefit payments directly at checkout. Founded in 2022, the fintech provides an API‑enabled payment platform that automates eligibility verification and claim processing, improving the intersection of healthcare financing and e‑commerce.
layout: provider
modified: '2026-09-28'
name: Binkey
nav: Providers
network: true
overview: 'Binkey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Payments, Healthcare, and Loyalty.


  Binkey''s developer surface includes documentation, engineering blog, and 15 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 12.1
      score: 14.2
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 19.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 14.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/binkey/binkey-2026-10-11T102235.png
security:
- kind: domain-security
  name: Binkey Domain Security
  slug: binkey-domain-security
  summary_line: TLSv1.3
slug: binkey
tags:
- Fintech
- Payments
- Healthcare
- Loyalty
website: https://www.binkey.com
---
