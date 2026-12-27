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
  href: https://artifacts.apis.io/mimosa-networks/llms/mimosa-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mimosa-networks-llms.txt
- group: agent
  href: https://artifacts.apis.io/mimosa-networks/well-known/mimosa-networks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimosa-networks-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimosa-networks/hosts/mimosa-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimosa-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/mimosa-networks/vendors/mimosa-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mimosa-networks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mimosa.co/legal/terms-use
- group: auth
  title: ''
  type: Security
  url: https://mimosa.co/legal/security
- group: company
  title: ''
  type: Newsroom
  url: https://mimosa.co/news/awb
- group: auth
  href: https://artifacts.apis.io/mimosa-networks/security/mimosa-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimosa-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mimosa.co/
- group: docs
  title: ''
  type: Documentation
  url: https://mimosa.co/support
- group: company
  title: ''
  type: Blog
  url: https://mimosa.co/blog
- group: operate
  title: ''
  type: Support
  url: https://mimosa.co/support
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mimosa.my.site.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mimosa.co/legal
- group: commercial
  href: https://artifacts.apis.io/mimosa-networks/terms/mimosa-networks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mimosa-networks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mimosa-networks/eligibility/mimosa-networks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mimosa-networks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mimosa-networks/data-license/mimosa-networks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mimosa-networks-data-license.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 401
    url: https://mimosa.my.site.com/mcp/v1
  - status: 200
    url: https://mimosa.co/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-26'
description: Mimosa Networks provides fixed wireless access solutions, delivering ultra‑reliable, high‑speed connectivity up to 3 Gbps for point‑to‑point and point‑to‑multipoint networks. Their product portfolio includes the 6 Series PTP and PTMP radios, antennas, accessories, and cloud‑based management, serving cable operators, multi‑family, public safety, and other sectors.
layout: provider
modified: '2026-10-26'
name: Mimosa Networks
nav: Providers
network: true
overview: 'Mimosa Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fixed Wireless, Connectivity, Networking, and Infrastructure.


  Mimosa Networks'' developer surface includes documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mimosa-networks/mimosa-networks-2026-11-03T135620.png
security:
- kind: domain-security
  name: Mimosa Networks Domain Security
  slug: mimosa-networks-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mimosa-networks
tags:
- Company
- Fixed Wireless
- Connectivity
- Networking
- Infrastructure
website: https://mimosa.co/
---
