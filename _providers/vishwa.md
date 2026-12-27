---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/vishwa/plans/vishwa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vishwa-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.vishwa.ai/security
- group: auth
  href: https://artifacts.apis.io/vishwa/authentication/vishwa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vishwa-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vishwa/llms/vishwa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vishwa-llms.txt
- group: agent
  href: https://artifacts.apis.io/vishwa/well-known/vishwa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vishwa-well-known.yml
- group: other
  href: https://artifacts.apis.io/vishwa/hosts/vishwa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vishwa-hosts.yml
- group: other
  href: https://artifacts.apis.io/vishwa/vendors/vishwa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vishwa-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vishwa.ai/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.vishwa.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vishwa.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://vishwa.ai/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://vishwa.ai/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.vishwa.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.vishwa.ai/docs/quickstart/automate-invoice-processing
- group: docs
  title: ''
  type: APIReference
  url: https://www.vishwa.ai/api-reference
- group: auth
  href: https://artifacts.apis.io/vishwa/security/vishwa-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vishwa-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vishwa/security/vishwa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vishwa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.vishwa.ai/
- group: commercial
  href: https://artifacts.apis.io/vishwa/terms/vishwa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vishwa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vishwa/privacy/vishwa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vishwa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vishwa/compliance/vishwa-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vishwa-compliance.yml
- group: other
  href: https://artifacts.apis.io/vishwa/eligibility/vishwa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vishwa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vishwa/ai-preferences/vishwa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vishwa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vishwa/data-license/vishwa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vishwa-data-license.yml
coverage:
  checked: '2026-10-26'
  detail: Home page and docs are served as a JavaScript-rendered Next.js application with no machine-readable spec.
  evidence:
  - status: 200
    url: https://www.vishwa.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-26'
description: Vishwa AI is an AI underwriting platform for credit teams, enabling screening, diligence, underwriting, and monitoring of deals across private credit, commercial real estate, private equity, and institutional lending. The platform extracts data, verifies with experts, and provides a 100% audit trail, tying every output back to source documents for comprehensive compliance and risk analytics.
image: https://vishwa.ai/og/default.png
layout: provider
modified: '2026-10-26'
name: Vishwa
nav: Providers
network: true
overview: 'Vishwa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fintech, Underwriting, and Credit.


  Vishwa''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 19 more developer resources.'
plans:
- name: Vishwa Plans Pricing
  plan_count: 1
  slug: vishwa-plans-pricing
random_paper: 18
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 16.6
      score: 23.3
      weight: 0.15
    base: 28.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vishwa/vishwa-2026-11-03T145850.png
security:
- kind: authentication
  name: Vishwa Authentication
  slug: vishwa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vishwa Domain Security
  slug: vishwa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vishwa Trust Center
  slug: vishwa-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, FIPS 140
slug: vishwa
tags:
- Company
- Artificial Intelligence
- Fintech
- Underwriting
- Credit
website: https://www.vishwa.ai/
---
