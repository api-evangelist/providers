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
    markdown_negotiation: true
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
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/praetorian/well-known/praetorian-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/praetorian-well-known.yml
- group: auth
  href: https://artifacts.apis.io/praetorian/security/praetorian-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/praetorian-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/praetorian/llms/praetorian-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/praetorian-llms.txt
- group: other
  href: https://artifacts.apis.io/praetorian/hosts/praetorian-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/praetorian-hosts.yml
- group: other
  href: https://artifacts.apis.io/praetorian/vendors/praetorian-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/praetorian-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.praetorian.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.praetorian.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.praetorian.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.praetorian.com/news/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/praetorian-inc
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.praetorian.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://portal.praetorian.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.praetorian.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.praetorian.com/
- group: auth
  href: https://artifacts.apis.io/praetorian/security/praetorian-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/praetorian-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/praetorian/security/praetorian-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/praetorian-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.praetorian.com/
coverage:
  checked: '2026-12-19'
  detail: No public machine‑readable API specification was found after probing common spec URLs.
  evidence:
  - status: error
    url: https://api.praetorian.com/openapi.json
  - status: error
    url: https://api.praetorian.com/swagger.json
  - status: error
    url: https://www.praetorian.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Praetorian provides continuous offensive security services, delivering automated vulnerability discovery, penetration testing, and risk management solutions to help organizations proactively identify and remediate security weaknesses across their digital assets. Their platform integrates AI-driven threat modeling with expert security consulting to offer comprehensive protection against evolving cyber threats.
image: https://www.praetorian.com/wp-content/uploads/2024/07/praetorian-logo-square.png
layout: provider
modified: '2026-12-19'
name: Praetorian
nav: Providers
network: true
overview: 'Praetorian is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Offensive Security, Vulnerability Management, Artificial Intelligence, and Continuous Testing.


  Praetorian''s developer surface includes changelog, engineering blog, documentation, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 18.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.81
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Praetorian Domain Security
  slug: praetorian-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Praetorian Vulnerability Disclosure
  slug: praetorian-vulnerability-disclosure
  summary_line: no policy recorded
slug: praetorian
tags:
- Security
- Offensive Security
- Vulnerability Management
- Artificial Intelligence
- Continuous Testing
website: https://www.praetorian.com/
---
