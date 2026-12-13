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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Developer portal for Walnai services
  name: Walnai API
  slug: walnai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/walnai-com/hosts/walnai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/walnai-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/walnai-com/vendors/walnai-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/walnai-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/walnai-com/packages/walnai-com-packages.yml
  title: ''
  type: SDKs
  url: packages/walnai-com-packages.yml
- group: build
  href: https://artifacts.apis.io/walnai-com/packages/walnai-com-packages.yml
  title: ''
  type: Packages
  url: packages/walnai-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://walnai.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://walnai.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://walnai.com/developers
- group: company
  title: ''
  type: Blog
  url: https://walnai.com/blog/why-are-we-different
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Walnai
- group: auth
  href: https://artifacts.apis.io/walnai-com/security/walnai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walnai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://walnai.com/
coverage:
  checked: '2026-11-28'
  detail: Developer portal pages return 403 bot protection, preventing access to machine-readable specs.
  evidence:
  - status: 403
    url: https://walnai.com/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: 'walnai-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://walnai.com/LogoFull.png
layout: provider
modified: '2026-11-28'
name: walnai-com
nav: Providers
network: true
overview: 'walnai-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  walnai-com''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 11.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 39.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: walnai-com Domain Security
  slug: walnai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: walnai-com
tags:
- Company
website: https://walnai.com/
---
