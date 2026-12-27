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
  href: https://artifacts.apis.io/pazcare/llms/pazcare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pazcare-llms.txt
- group: other
  href: https://artifacts.apis.io/pazcare/hosts/pazcare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pazcare-hosts.yml
- group: other
  href: https://artifacts.apis.io/pazcare/vendors/pazcare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pazcare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pazcare.com/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.pazcare.com/portal/en/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pazcare.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.pazcare.com/blog/hr-tools
- group: auth
  href: https://artifacts.apis.io/pazcare/security/pazcare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pazcare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pazcare.com
coverage:
  checked: '2026-12-18'
  detail: No public developer program or API documentation found on the website.
  evidence:
  - status: 200
    url: https://www.pazcare.com
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Pazcare provides employee insurance and benefits solutions for Indian companies, offering group health insurance, personal accident, term life, wellness packages, and digital HR tools. Their platform combines insurance, wellness, tax benefits and support in a unified digital-first experience, with 24/7 customer service and a mobile app for employees.
image: https://cdn.prod.website-files.com/6145f7146a1337faae24d53f/69a17bc6980a1d8e060d38ba_Screenshot%202026-02-27%20at%204.40.04%E2%80%AFPM.png
layout: provider
modified: '2026-12-18'
name: Pazcare
nav: Providers
network: true
overview: 'Pazcare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Employee Benefits, Health, Wellness, and Human Resources.


  Pazcare''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.16
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pazcare Domain Security
  slug: pazcare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pazcare
tags:
- Insurance
- Employee Benefits
- Health
- Wellness
- Human Resources
website: https://www.pazcare.com
---
