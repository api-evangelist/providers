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
- description: API documentation not publicly available; the provider's site offers consulting services.
  name: Culture API
  slug: culture-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/culture/llms/culture-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/culture-llms.txt
- group: other
  href: https://artifacts.apis.io/culture/hosts/culture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/culture-hosts.yml
- group: other
  href: https://artifacts.apis.io/culture/vendors/culture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/culture-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://culturepartners.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://culturepartners.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/culture/security/culture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/culture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://culturepartners.com/
- group: commercial
  href: https://artifacts.apis.io/culture/terms/culture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/culture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/culture/privacy/culture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/culture-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/culture/eligibility/culture-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/culture-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/culture/data-license/culture-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/culture-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: The provider's host trust.culturepartners.com returns HTML for typical OpenAPI URLs, with no machine‑readable contract discovered.
  evidence:
  - status: 200
    url: https://trust.culturepartners.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Culture Partners provides organizational culture consulting, helping companies achieve better results through clarity, alignment, and accountability. Their services include strategic alignment, executive leadership consulting, change activation, and industry‑specific solutions such as healthcare and manufacturing. The firm leverages 37 years of research and proprietary IP to drive measurable outcomes like increased EBITDA and employee NPS.
image: https://culturepartners.com/favicon.ico
layout: provider
modified: '2026-10-11'
name: Culture
nav: Providers
network: true
overview: Culture is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consulting, Organizational Culture, Change Management, and Leadership.
random_paper: 12
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/culture/culture-2026-11-03T125759.png
security:
- kind: domain-security
  name: Culture Domain Security
  slug: culture-domain-security
  summary_line: TLSv1.3 · DMARC
slug: culture
tags:
- Company
- Consulting
- Organizational Culture
- Change Management
- Leadership
website: https://culturepartners.com/
---
