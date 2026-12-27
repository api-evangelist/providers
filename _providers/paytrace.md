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
- description: Our V3 API provides a modern, efficient, developer‑friendly approach to building and integrating web services and applications.
  name: PayTrace API
  slug: paytrace-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/paytrace/changelog/paytrace-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paytrace-changelog.yml
- group: design
  href: https://artifacts.apis.io/paytrace/conformance/paytrace-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paytrace-conformance.yml
- group: other
  href: https://artifacts.apis.io/paytrace/hosts/paytrace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paytrace-hosts.yml
- group: other
  href: https://artifacts.apis.io/paytrace/vendors/paytrace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paytrace-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://paytrace.net/security
- group: start
  title: ''
  type: GettingStarted
  url: https://paytrace.net/resources/merchant-onboarding
- group: auth
  href: https://artifacts.apis.io/paytrace/security/paytrace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paytrace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paytrace.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://paytrace.net/developers
- group: company
  title: ''
  type: Blog
  url: https://paytrace.net/blog
- group: operate
  title: ''
  type: Support
  url: https://paytrace.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paytrace.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paytrace.net/privacy
- group: commercial
  href: https://artifacts.apis.io/paytrace/terms/paytrace-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paytrace-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paytrace/privacy/paytrace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paytrace-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paytrace/eligibility/paytrace-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paytrace-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paytrace/ai-preferences/paytrace-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paytrace-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paytrace/data-license/paytrace-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paytrace-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: The developer portal provides HTML documentation but no discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://paytrace.net/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: PayTrace provides payment processing solutions for merchants, offering a suite of APIs that enable online, mobile, and in‑store transactions. The platform supports credit, debit, ACH, and tokenized payments, with features such as fraud detection, recurring billing, and detailed reporting. PayTrace’s developer portal offers comprehensive documentation, SDKs, and sandbox environments to help businesses integrate payment capabilities quickly and securely.
layout: provider
modified: '2026-10-26'
name: PayTrace
nav: Providers
network: true
overview: 'PayTrace is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, and Merchant Services.


  PayTrace''s developer surface includes changelog, getting-started guide, engineering blog, support, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    base: 21.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.66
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
    developer_ergonomics: 27.9
    discoverability: 44.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paytrace/paytrace-2026-11-03T141044.png
security:
- kind: domain-security
  name: PayTrace Domain Security
  slug: paytrace-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paytrace
tags:
- Company
- Payments
- Fintech
- Merchant Services
website: https://paytrace.net/
---
