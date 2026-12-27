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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/boh/llms/boh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boh-llms.txt
- group: other
  href: https://artifacts.apis.io/boh/hosts/boh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boh-hosts.yml
- group: other
  href: https://artifacts.apis.io/boh/vendors/boh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boh/security/boh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boh.ai/
- group: company
  title: ''
  type: Blog
  url: https://boh.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://boh.ai/get-in-touch
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boh.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boh.ai/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/boh/terms/boh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boh/privacy/boh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boh/eligibility/boh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boh/ai-preferences/boh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boh/data-license/boh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boh-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: No OpenAPI or other machine-readable contract found at https://api.boh.ai/openapi.json (no response).
  evidence:
  - status: 0
    url: https://api.boh.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: Boh provides a comprehensive partner solution for restaurant repairs, maintenance, and compliance across Southern California. It coordinates vendor services, handles emergency repairs, and manages compliance documentation, helping restaurant operators reduce downtime and operational costs. The platform offers a wide range of services from HVAC and refrigeration repair to fire suppression maintenance, ensuring kitchens stay operational and meet regulatory standards.
image: https://boh.ai/og-default.png
layout: provider
modified: '2026-10-12'
name: Boh
nav: Providers
network: true
overview: 'Boh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Maintenance, Compliance, and Repair.


  Boh''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.66
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boh/boh-2026-11-03T122123.png
security:
- kind: domain-security
  name: Boh Domain Security
  slug: boh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: boh
tags:
- Company
- Restaurant
- Maintenance
- Compliance
- Repair
website: https://boh.ai/
---
