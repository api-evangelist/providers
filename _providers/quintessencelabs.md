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
  href: https://artifacts.apis.io/quintessencelabs/hosts/quintessencelabs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/quintessencelabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/quintessencelabs/vendors/quintessencelabs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/quintessencelabs-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.quintessencelabs.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quintessencelabs.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.quintessencelabs.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.quintessencelabs.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.quintessencelabs.com/blog
- group: auth
  href: https://artifacts.apis.io/quintessencelabs/security/quintessencelabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quintessencelabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quintessencelabs.com/
coverage:
  checked: '2026-12-20'
  detail: Quintessencelabs provides quantum security products but does not expose a public API or developer program.
  evidence:
  - status: 200
    url: https://www.quintessencelabs.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: QuintessenceLabs provides quantum‑enhanced cybersecurity solutions, including key and policy management, cryptographic asset management, quantum random number generators, and quantum key distribution. Its customers are financial institutions, government agencies, and global enterprises that need to protect sensitive data and prepare for post‑quantum cryptography.
layout: provider
modified: '2026-12-20'
name: Quintessencelabs
nav: Providers
network: true
overview: 'Quintessencelabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Quantum Cybersecurity, Post-Quantum Cryptography, Key Management, Random Number Generation, and Quantum Key Distribution.


  Quintessencelabs'' developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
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
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Quintessencelabs Domain Security
  slug: quintessencelabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quintessencelabs
tags:
- Quantum Cybersecurity
- Post-Quantum Cryptography
- Key Management
- Random Number Generation
- Quantum Key Distribution
- Data Protection
website: https://www.quintessencelabs.com/
---
