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
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/maxst/changelog/maxst-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/maxst-changelog.yml
- group: auth
  href: https://artifacts.apis.io/maxst/security/maxst-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maxst-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/maxst/hosts/maxst-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxst-hosts.yml
- group: auth
  href: https://artifacts.apis.io/maxst/security/maxst-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maxst-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maxst/security/maxst-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxst-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bitmax.im
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.maxst.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.maxst.com/Doc
- group: docs
  title: ''
  type: APIReference
  url: https://developer.maxst.com/Doc
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.maxst.com/Features
coverage:
  checked: '2026-12-15'
  detail: Developer portal pages are rendered via JavaScript and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developer.maxst.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-15'
description: Maxst (also known as BITMAX) is a technology company specializing in augmented reality, AI security, blockchain investment, and industrial AR solutions. It offers a suite of platforms including AR SDKs, digital twin, metaverse, and AI-driven security tools for enterprises and developers. The company provides developer resources, SDK downloads, and cloud services to enable AR app creation and industrial automation.
layout: provider
modified: '2026-12-15'
name: Maxst
nav: Providers
network: true
overview: 'Maxst is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Augmented Reality, Artificial Intelligence, Blockchain, and Industrial.


  Maxst''s developer surface includes changelog, documentation, API reference, getting-started guide, and 6 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 14.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.47
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 37.2
    discoverability: 44.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maxst Domain Security
  slug: maxst-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: Maxst Vulnerability Disclosure
  slug: maxst-vulnerability-disclosure
  summary_line: no policy recorded
slug: maxst
tags:
- Company
- Augmented Reality
- Artificial Intelligence
- Blockchain
- Industrial
- Metaverse
website: https://bitmax.im
---
