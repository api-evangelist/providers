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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Built platform offering real‑estate finance services.
  name: Built API
  slug: built-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/builttechnologiesinc/plans/builttechnologiesinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/builttechnologiesinc-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getbuilt.com/
- group: agent
  href: https://artifacts.apis.io/builttechnologiesinc/llms/builttechnologiesinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/builttechnologiesinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/builttechnologiesinc/well-known/builttechnologiesinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/builttechnologiesinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/builttechnologiesinc/hosts/builttechnologiesinc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/builttechnologiesinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/builttechnologiesinc/vendors/builttechnologiesinc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/builttechnologiesinc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbuilt.com/legal/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.getbuilt.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getbuilt.com/
- group: auth
  title: ''
  type: Security
  url: https://getbuilt.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbuilt.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://getbuilt.com/products/lien-waiver-management-payments/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://getbuilt.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getbuilt.com/developers/
- group: company
  title: ''
  type: Blog
  url: https://getbuilt.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.getbuilt.com/docs/new-account-setup
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getbuilt.com/
- group: auth
  href: https://artifacts.apis.io/builttechnologiesinc/security/builttechnologiesinc-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/builttechnologiesinc-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/builttechnologiesinc/security/builttechnologiesinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/builttechnologiesinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbuilt.com
- group: commercial
  href: https://artifacts.apis.io/builttechnologiesinc/terms/builttechnologiesinc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/builttechnologiesinc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/builttechnologiesinc/privacy/builttechnologiesinc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/builttechnologiesinc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/builttechnologiesinc/compliance/builttechnologiesinc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/builttechnologiesinc-compliance.yml
- group: other
  href: https://artifacts.apis.io/builttechnologiesinc/eligibility/builttechnologiesinc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/builttechnologiesinc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/builttechnologiesinc/ai-preferences/builttechnologiesinc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/builttechnologiesinc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/builttechnologiesinc/data-license/builttechnologiesinc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/builttechnologiesinc-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://app.getbuilt.com/mcp
  - status: 200
    url: https://getbuilt.com
  - status: 403
    url: https://equityzen.com/company/builttechnologiesinc
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Builttechnologiesinc, operating as Built, provides an AI‑first real‑estate and construction finance platform. It connects lenders, owners, and developers to automate draw management, underwriting, risk mitigation, and portfolio reporting. Powered by a dataset of over $3 trillion in real‑estate finance data, Built’s platform offers tools for loan administration, compliance tracking, lien‑waiver management, and more, helping customers reduce risk and accelerate capital flow.
image: https://getbuilt.com/wp-content/uploads/2025/07/Open-Graph-Image-Opt-02.png
layout: provider
modified: '2026-10-06'
name: Builttechnologiesinc
nav: Providers
network: true
overview: 'Builttechnologiesinc is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Construction Finance, Artificial Intelligence, and Fintech.


  Builttechnologiesinc''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 21 more developer resources.'
plans:
- name: Builttechnologiesinc Plans Pricing
  plan_count: 1
  slug: builttechnologiesinc-plans-pricing
random_paper: 22
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 29.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/builttechnologiesinc/builttechnologiesinc-2026-11-03T122747.png
security:
- kind: domain-security
  name: Builttechnologiesinc Domain Security
  slug: builttechnologiesinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Builttechnologiesinc Trust Center
  slug: builttechnologiesinc-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, HIPAA, FedRAMP, GDPR
slug: builttechnologiesinc
tags:
- Company
- Real Estate
- Construction Finance
- Artificial Intelligence
- Fintech
website: https://getbuilt.com
---
