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
  href: https://artifacts.apis.io/tidal-cyber/llms/tidal-cyber-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tidal-cyber-llms.txt
- group: other
  href: https://artifacts.apis.io/tidal-cyber/hosts/tidal-cyber-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tidal-cyber-hosts.yml
- group: other
  href: https://artifacts.apis.io/tidal-cyber/vendors/tidal-cyber-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tidal-cyber-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tidalcyber.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tidalcyber.com/privacy-security
- group: company
  title: ''
  type: Newsroom
  url: https://www.tidalcyber.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://assets.tidalcyber.com/media/docs/defensive-measures-against-ransomware-october-2023.pdf
- group: company
  title: ''
  type: Blog
  url: https://www.tidalcyber.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tidalcyber
- group: auth
  href: https://artifacts.apis.io/tidal-cyber/security/tidal-cyber-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tidal-cyber-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tidalcyber.com/
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI or other machine-readable spec found despite probing known API hosts.
  evidence:
  - status: 0
    url: https://api.tidalcyber.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Tidal Cyber provides threat‑led defense solutions, offering AI‑driven platforms such as Enterprise and Community Editions, NARC AI integrations, and comprehensive threat‑research, prioritization, and defensive‑stack optimization services. Their mission is to make adaptive cyber defense practical across industries like finance, healthcare, private equity, technology, and retail.
image: https://assets.tidalcyber.com/media/tidal-featured-image.jpg
layout: provider
modified: '2026-12-23'
name: Tidal Cyber
nav: Providers
network: true
overview: 'Tidal Cyber is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, Threat Intelligence, Artificial Intelligence, Defense Platform, and Enterprise.


  Tidal Cyber''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 12.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tidal Cyber Domain Security
  slug: tidal-cyber-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tidal-cyber
tags:
- Cybersecurity
- Threat Intelligence
- Artificial Intelligence
- Defense Platform
- Enterprise
website: https://www.tidalcyber.com/
---
