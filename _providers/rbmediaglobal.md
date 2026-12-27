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
- group: auth
  href: https://artifacts.apis.io/rbmediaglobal/security/rbmediaglobal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rbmediaglobal-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/rbmediaglobal/llms/rbmediaglobal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rbmediaglobal-llms.txt
- group: auth
  href: https://artifacts.apis.io/rbmediaglobal/well-known/rbmediaglobal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rbmediaglobal-security.txt
- group: agent
  href: https://artifacts.apis.io/rbmediaglobal/well-known/rbmediaglobal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rbmediaglobal-well-known.yml
- group: other
  href: https://artifacts.apis.io/rbmediaglobal/hosts/rbmediaglobal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rbmediaglobal-hosts.yml
- group: other
  href: https://artifacts.apis.io/rbmediaglobal/vendors/rbmediaglobal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rbmediaglobal-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rbmediaglobal.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://rbmediaglobal.com/category/news/
- group: auth
  href: https://artifacts.apis.io/rbmediaglobal/security/rbmediaglobal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rbmediaglobal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rbmediaglobal/security/rbmediaglobal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rbmediaglobal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rbmediaglobal.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://rbmediaglobal.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Rbmediaglobal, operating under the brand RBmedia, is the world’s leading audiobook publisher, offering a catalog of over 110,000 titles and releasing more than 10,000 new audiobooks each year. The company provides digital retail and library distribution services globally, reaching millions of listeners across various platforms and devices. Its mission is to make audiobooks accessible and engaging for audiences worldwide, leveraging a robust digital infrastructure and partnerships with publishers and retailers.
image: https://rbmediaglobal.com/wp-content/uploads/2022/01/gen-img6.jpg
layout: provider
modified: '2026-12-14'
name: Rbmediaglobal
nav: Providers
network: true
overview: Rbmediaglobal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Audiobook, Publishing, Media, and Digital.
random_paper: 29
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rbmediaglobal Domain Security
  slug: rbmediaglobal-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rbmediaglobal Vulnerability Disclosure
  slug: rbmediaglobal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rbmediaglobal
tags:
- Company
- Audiobook
- Publishing
- Media
- Digital
website: https://rbmediaglobal.com
---
