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
api_count: 1
apis:
- description: Developer API for managing email domains, mailboxes, tags, analytics, and warmup scores.
  name: Aerosend API
  slug: aerosend-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aerosend-io/plans/aerosend-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aerosend-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aerosend-io/llms/aerosend-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerosend-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aerosend-io/well-known/aerosend-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aerosend-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aerosend-io/hosts/aerosend-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aerosend-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aerosend-io/vendors/aerosend-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aerosend-io-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.aerosend.io/signup
- group: auth
  href: https://artifacts.apis.io/aerosend-io/security/aerosend-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerosend-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aerosend.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.aerosend.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aerosend.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aerosend.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aerosend.io/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.aerosend.io/blog/
- group: commercial
  href: https://artifacts.apis.io/aerosend-io/terms/aerosend-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aerosend-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aerosend-io/privacy/aerosend-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aerosend-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aerosend-io/eligibility/aerosend-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aerosend-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aerosend-io/data-license/aerosend-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aerosend-io-data-license.yml
created: '2026-10-31'
description: Aerosend provides an email deliverability platform for cold email outreach, offering domain burn alerts, deliverability checking tools, and integrations with cold‑email services. Founded in 2024 by Namit Jindal and Prabhu Rengaswamy, the company builds private infrastructure to improve reply rates and inbox placement for high‑volume campaigns. It offers a suite of tools including domain monitoring, data tools, pricing plans, and a developer API for programmatic access.
image: https://www.aerosend.io/wp-content/uploads/2026/03/aerosend-og-image-1.png
layout: provider
modified: '2026-10-31'
name: Aerosend
nav: Providers
network: true
overview: 'Aerosend is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email Deliverability, Cold Email, Software-as-a-Service, and Marketing.


  Aerosend''s developer surface includes signup flow, API reference, pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Aerosend Plans Pricing
  plan_count: 2
  slug: aerosend-io-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 15
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aerosend-io/aerosend-io-2026-12-08T091343.png
security:
- kind: domain-security
  name: Aerosend Domain Security
  slug: aerosend-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aerosend-io
tags:
- Email Deliverability
- Cold Email
- Software-as-a-Service
- Marketing
website: https://aerosend.io/
---
