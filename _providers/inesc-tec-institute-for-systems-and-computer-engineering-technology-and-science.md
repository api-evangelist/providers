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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/well-known/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-well-known.yml
- group: other
  href: https://artifacts.apis.io/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/hosts/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-hosts.yml
- group: build
  href: https://artifacts.apis.io/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/packages/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-packages.yml
  title: ''
  type: SDKs
  url: packages/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-packages.yml
- group: build
  href: https://artifacts.apis.io/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/packages/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-packages.yml
  title: ''
  type: Packages
  url: packages/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.inesctec.pt/en/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/INESCTEC
- group: auth
  href: https://artifacts.apis.io/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/security/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inesctec.pt/en
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.inesctec.pt/en
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: INESC TEC - Institute for Systems and Computer Engineering, Technology and Science is a leading research institute in Portugal, focusing on advanced systems and computer engineering, technology development, and scientific innovation. It collaborates with industry and academia to drive cutting‑edge research, develop technology solutions, and foster knowledge transfer across multiple domains, including artificial intelligence, robotics, and telecommunications.
layout: provider
modified: '2026-10-23'
name: INESC TEC - Institute for Systems and Computer Engineering, Technology and Science
nav: Providers
network: true
overview: INESC TEC - Institute for Systems and Computer Engineering, Technology and Science is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Technology, Engineering, and Innovation.
random_paper: 6
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.73
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science/inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-2026-11-03T133751.png
security:
- kind: domain-security
  name: INESC TEC - Institute for Systems and Computer Engineering, Technology and Science Domain Security
  slug: inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: inesc-tec-institute-for-systems-and-computer-engineering-technology-and-science
tags:
- Company
- Research
- Technology
- Engineering
- Innovation
website: https://www.inesctec.pt/en
---
