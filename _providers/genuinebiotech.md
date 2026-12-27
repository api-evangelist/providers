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
- group: other
  href: https://artifacts.apis.io/genuinebiotech/hosts/genuinebiotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genuinebiotech-hosts.yml
- group: other
  href: https://artifacts.apis.io/genuinebiotech/vendors/genuinebiotech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genuinebiotech-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genuinebiotech/security/genuinebiotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genuinebiotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/genuinebiotech
coverage:
  checked: '2026-12-02'
  detail: The only domain genuinebiotech.com resolves to a domain sale page, with no evidence of a software product or API.
  evidence:
  - status: 200
    url: https://genuinebiotech.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Genuinebiotech is a biotechnology company focused on developing innovative solutions in the field of personalized medicine and genomic analysis. The company leverages advanced data analytics and cutting‑edge laboratory techniques to provide services that enable researchers and clinicians to better understand genetic information and its implications for health. While the company’s detailed product portfolio is not publicly listed, its mission centers on accelerating scientific discovery and improving patient outcomes through high‑quality biotech services.
layout: provider
modified: '2026-12-02'
name: Genuinebiotech
nav: Providers
network: true
overview: Genuinebiotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Genomics, Personalized Medicine, and Data Analytics.
random_paper: 1
score:
  band: minimal
  composite: 2.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.53
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 2.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genuinebiotech/genuinebiotech-2026-12-08T211733.png
security:
- kind: domain-security
  name: Genuinebiotech Domain Security
  slug: genuinebiotech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: genuinebiotech
tags:
- Company
- Biotechnology
- Genomics
- Personalized Medicine
- Data Analytics
website: https://equityzen.com/company/genuinebiotech
---
