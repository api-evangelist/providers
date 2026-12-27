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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://hicleo.com/wahhh/
- group: agent
  href: https://artifacts.apis.io/hicleo-com/llms/hicleo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hicleo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hicleo-com/well-known/hicleo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hicleo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hicleo-com/hosts/hicleo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hicleo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hicleo-com/vendors/hicleo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hicleo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hicleo.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hicleo.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://hicleo.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.hicleo.com/
- group: auth
  href: https://artifacts.apis.io/hicleo-com/security/hicleo-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hicleo-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hicleo-com/security/hicleo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hicleo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hicleo.com/
- group: commercial
  href: https://artifacts.apis.io/hicleo-com/terms/hicleo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hicleo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hicleo-com/privacy/hicleo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hicleo-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hicleo-com/eligibility/hicleo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hicleo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hicleo-com/ai-preferences/hicleo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hicleo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hicleo-com/data-license/hicleo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hicleo-com-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://hicleo.com/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Cleo provides a holistic, cost‑saving caregiving support platform for working parents, caregivers, employers, health plans, and consultants. It offers proactive family care solutions that claim up to 3× ROI, improving workforce productivity, employee retention, and mental health while reducing healthcare costs across the globe.
layout: provider
modified: '2026-10-25'
name: Cleo
nav: Providers
network: true
overview: 'Cleo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Caregiving, Health, Employer, and Family.


  Cleo''s developer surface includes documentation and 16 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.02
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hicleo-com/hicleo-com-2026-11-03T133359.png
security:
- kind: domain-security
  name: Cleo Domain Security
  slug: hicleo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Cleo Trust Center
  slug: hicleo-com-trust-center
  summary_line: SOC 2, GDPR
slug: hicleo-com
tags:
- Company
- Caregiving
- Health
- Employer
- Family
- Platform
website: https://hicleo.com/
---
