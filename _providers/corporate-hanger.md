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
  href: https://artifacts.apis.io/corporate-hanger/llms/corporate-hanger-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corporate-hanger-llms.txt
- group: other
  href: https://artifacts.apis.io/corporate-hanger/hosts/corporate-hanger-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corporate-hanger-hosts.yml
- group: other
  href: https://artifacts.apis.io/corporate-hanger/vendors/corporate-hanger-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corporate-hanger-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.hanger.com/
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.hanger.com/news/
- group: auth
  href: https://artifacts.apis.io/corporate-hanger/security/corporate-hanger-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corporate-hanger-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://corporate.hanger.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.hanger.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.hanger.com/privacy-policy/
coverage:
  checked: '2026-12-13'
  detail: No public API documentation or machine-readable contract found on corporate.hanger.com or its subdomains.
  evidence:
  - status: 200
    url: https://corporate.hanger.com
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Hanger, Inc. is a purpose‑driven company with a vision to lead the orthotic and prosthetic markets, empowering human potential. It operates under the corporate brand Hanger, Inc., offering services and products that support orthotic and prosthetic care, aiming to improve quality of life through innovative solutions and patient‑focused technology.
image: https://corporate.hanger.com/wp-content/uploads/2022/03/hero-jamie-mobile.png
layout: provider
modified: '2026-12-13'
name: Corporate Hanger
nav: Providers
network: true
overview: 'Corporate Hanger is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Orthotics, Prosthetics, Medical Devices, and Innovation.


  Corporate Hanger''s developer surface includes support and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Corporate Hanger Domain Security
  slug: corporate-hanger-domain-security
  summary_line: TLSv1.3 · DMARC
slug: corporate-hanger
tags:
- Healthcare
- Orthotics
- Prosthetics
- Medical Devices
- Innovation
- Company
website: https://corporate.hanger.com
---
