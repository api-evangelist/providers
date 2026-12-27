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
- description: Clerq provides a next‑generation bank payments platform with developer tools and sandbox environments.
  name: Clerq API
  slug: clerq-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/clerq/well-known/clerq-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/clerq-status-security.txt
- group: agent
  href: https://artifacts.apis.io/clerq/well-known/clerq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clerq-well-known.yml
- group: other
  href: https://artifacts.apis.io/clerq/hosts/clerq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clerq-hosts.yml
- group: other
  href: https://artifacts.apis.io/clerq/vendors/clerq-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clerq-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clerq.io/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.clerq.io/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clerq.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clerq.io/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.clerq.io/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clerq.io/
- group: auth
  href: https://artifacts.apis.io/clerq/security/clerq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clerq.io/
- group: commercial
  href: https://artifacts.apis.io/clerq/terms/clerq-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clerq-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clerq/privacy/clerq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clerq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clerq/eligibility/clerq-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clerq-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/clerq/ai-preferences/clerq-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/clerq-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/clerq/data-license/clerq-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clerq-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: API spec at https://api.clerq.io/openopenapi.json requires authentication, returning 401 Unauthorized.
  evidence:
  - status: 401
    url: https://api.clerq.io/openapi.json
  reason: partner-login
  state: gated
created: '2026-10-08'
description: Clerq provides a next‑generation bank payments platform that enables businesses to accept low‑cost, guaranteed payments directly from customers’ bank accounts, both online and in‑store. By integrating with over 5,000 banks, Clerc reduces card processing fees by up to 75 % and offers chargeback guarantees, helping merchants increase conversion and cut costs. The platform serves sectors such as automotive, powersports, and e‑commerce, offering developer tools, sandbox environments, and comprehensive documentation.
image: https://cdn.prod.website-files.com/676951a41dbbf55924fcf5bc/676ac6bea62814a1d991a40e_Frame%201321315344%20(1).png
layout: provider
modified: '2026-10-08'
name: Clerq
nav: Providers
network: true
overview: 'Clerq is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Banking, and B2B.


  Clerq''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 20.4
      score: 14.1
      weight: 0.15
    base: 17.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 23.8
  previous_composite: 16.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/clerq/clerq-2026-11-03T124359.png
security:
- kind: domain-security
  name: Clerq Domain Security
  slug: clerq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: clerq
tags:
- Payments
- Fintech
- Banking
- B2B
website: https://www.clerq.io/
---
