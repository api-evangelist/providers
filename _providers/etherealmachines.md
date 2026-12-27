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
- description: API reference for Etherealmachines platform (no public spec found).
  name: Etherealmachines API
  slug: etherealmachines-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/etherealmachines/hosts/etherealmachines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/etherealmachines-hosts.yml
- group: other
  href: https://artifacts.apis.io/etherealmachines/vendors/etherealmachines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/etherealmachines-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://etherealmachines.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://etherealmachines.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://etherealmachines.com/blog
- group: auth
  href: https://artifacts.apis.io/etherealmachines/security/etherealmachines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/etherealmachines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://etherealmachines.com
coverage:
  checked: '2026-12-01'
  detail: No machine-readable API specification was found at the provider's API host.
  evidence:
  - status: unreachable
    url: https://api.etherealmachines.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Ethereal Machines, founded in 2014 in Bengaluru, India, designs, builds and operates its own 3‑ and 5‑axis CNC platforms. Certified to AS9100D, ISO 9001 and ISO/IEC 27001, the company delivers precision manufacturing for aerospace, electronics, medical and other industries, shipping globally and serving customers with high‑volume, high‑tolerance parts. It operates a single production floor, emphasizes secure and confidential handling of designs, and has been recognized with awards such as Best of Innovation at CES.
image: https://etherealmachines.com/media/em-assets/og-default.jpg
layout: provider
modified: '2026-12-01'
name: Etherealmachines
nav: Providers
network: true
overview: 'Etherealmachines is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, CNC, Aerospace, and Electronics.


  Etherealmachines'' developer surface includes engineering blog and 6 more developer resources.'
random_paper: 2
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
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
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Etherealmachines Domain Security
  slug: etherealmachines-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: etherealmachines
tags:
- Company
- Manufacturing
- CNC
- Aerospace
- Electronics
- Medical
website: https://etherealmachines.com
---
