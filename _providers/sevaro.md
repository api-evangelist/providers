---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/sevaro/security/sevaro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sevaro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sevaro.com/
- group: company
  title: ''
  type: Blog
  url: https://sevaro.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://sevaro.com/feed/
- group: operate
  title: ''
  type: Support
  url: https://sevaro.com/contact-us/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SevaroHealth
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sevaro.com/
- group: design
  href: https://artifacts.apis.io/sevaro/lifecycle/sevaro-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sevaro-lifecycle.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sevaro.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sevaro.com/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/sevaro/llms/sevaro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sevaro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sevaro/plans/sevaro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sevaro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sevaro/rate-limits/sevaro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sevaro-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sevaro/conformance/sevaro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sevaro-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/sevaro/terms/sevaro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sevaro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sevaro/privacy/sevaro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sevaro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sevaro/eligibility/sevaro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sevaro-eligibility.yml
coverage:
  checked: '2026-08-27'
  detail: 'Sevaro ships real software — the Synapse AI platform, Sevaro Video, Synapse for Providers, OneCall and a Triage mobile app, all listed as components on its own Atlassian Statuspage — but exclusively as an end-user clinical product sold to hospitals: api., developer. and docs.sevaro.com do not resolve in DNS, the Synapse AI product page markets "Integrations" and EMR connectivity without naming a single interface, and the only public host is a WordPress marketing site whose every /.well-known/ path 404s.'
  evidence:
  - status: 200
    url: https://sevaro.com/synapse-ai/
  - status: 404
    url: https://sevaro.com/.well-known/api-catalog
  - status: 404
    url: https://sevaro.com/openapi.json
  - status: 200
    url: https://sevaro.com/llms.txt
  - status: 200
    url: https://status.sevaro.com/api/v2/components.json
  reason: no-developer-program
  state: none
created: '2026-08-27'
description: Sevaro (Sevaro Health) is a physician-led virtual neurology company that delivers telestroke, teleneurohospitalist rounding, remote EEG, neuro-intensive care, neuro-rehab and ambulatory neurology clinic services to hospitals across the United States. Its clinical delivery runs on Synapse AI, an integrated telemedicine platform that unifies EMR access, imaging, video, automated urgent call routing (Sevaro OneCall), AI stroke triage, ambient documentation and analytics, with companion Sevaro Video, Synapse for Providers, Synapse Analytics and Triage by Sevaro mobile surfaces. Sevaro sells to hospital systems through a demo-and-contract motion; it publishes no public developer portal, API reference, or machine-readable API contract of any kind.
image: https://sevaro.com/wp-content/uploads/2024/10/logo-hor-black.svg
layout: provider
modified: '2026-08-27'
name: Sevaro
nav: Providers
network: true
overview: 'Sevaro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Teleneurology.


  Sevaro''s developer surface includes engineering blog, support, and 15 more developer resources.'
plans:
- name: Sevaro Plans Pricing
  plan_count: 0
  slug: sevaro-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: Sevaro Rate Limits
  slug: sevaro-rate-limits
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 12.1
      score: 13.4
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 15.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sevaro/sevaro-2026-09-02T155033.png
security:
- kind: domain-security
  name: Sevaro Domain Security
  slug: sevaro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sevaro
tags:
- Company
- Health
- Healthcare
- Telehealth
- Teleneurology
- Telestroke
- Neurology
- Artificial Intelligence
- Clinical Services
website: https://sevaro.com/
---
