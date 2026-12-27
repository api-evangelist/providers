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
  href: https://artifacts.apis.io/motif-neurotech/hosts/motif-neurotech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/motif-neurotech-hosts.yml
- group: other
  href: https://artifacts.apis.io/motif-neurotech/vendors/motif-neurotech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/motif-neurotech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://motifneuro.tech/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://motifneuro.tech/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://motifneuro.tech/news
- group: auth
  href: https://artifacts.apis.io/motif-neurotech/security/motif-neurotech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motif-neurotech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.motifneuro.tech
coverage:
  checked: '2026-12-16'
  detail: Motif Neurotech provides therapeutic devices but does not expose a public API.
  evidence:
  - status: 200
    url: https://motifneuro.tech/
  reason: tenant-only
  state: none
created: '2026-12-16'
description: Motif Neurotech builds therapeutic brain‑computer interface devices that monitor and help regulate mental health and performance. Their platform combines neurotechnology with AI to provide real‑time insights, enabling users to track stress, focus, and emotional states. The company aims to advance mental‑health care through non‑invasive wearable sensors and data‑driven interventions, targeting both clinical trials and consumer wellness markets.
image: https://cdn.prod.website-files.com/671bc5b6f9174731bd5bd829/68700827ad5617f086406124_Home%20-%20Open%20Graph%20(1).png
layout: provider
modified: '2026-12-16'
name: Motif Neurotech
nav: Providers
network: true
overview: Motif Neurotech is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Neurotechnology, Brain-Computer Interface, Mental Health, and Wearable Devices.
random_paper: 1
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 12.1
      score: 9.3
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.98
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Motif Neurotech Domain Security
  slug: motif-neurotech-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: motif-neurotech
tags:
- Company
- Neurotechnology
- Brain-Computer Interface
- Mental Health
- Wearable Devices
website: https://www.motifneuro.tech
---
