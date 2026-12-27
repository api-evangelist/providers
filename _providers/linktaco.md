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
  href: https://artifacts.apis.io/linktaco/security/linktaco-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/linktaco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linktaco/well-known/linktaco-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linktaco-security.txt
- group: agent
  href: https://artifacts.apis.io/linktaco/well-known/linktaco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linktaco-well-known.yml
- group: other
  href: https://artifacts.apis.io/linktaco/hosts/linktaco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linktaco-hosts.yml
- group: auth
  href: https://artifacts.apis.io/linktaco/security/linktaco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linktaco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linktaco/security/linktaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linktaco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linktaco.com/
- group: company
  title: ''
  type: Blog
  url: https://linktaco.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://linktaco.com/accounts/register
coverage:
  checked: '2026-10-28'
  detail: The provider's website offers no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://linktaco.com
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: LinkTaco is an open‑source platform that combines bookmarking, link shortening, and curated list creation into a single self‑hostable service. Users can save, tag, and organize hundreds of thousands of links, generate short URLs, and build shareable collections with analytics. The platform emphasizes community‑driven development, privacy, and freedom from vendor lock‑in, offering a free tier with no hidden fees and optional paid plans for advanced features.
image: https://s3.amazonaws.com/linktaco/media/web/lt-social-image.png
layout: provider
modified: '2026-10-28'
name: LinkTaco
nav: Providers
network: true
overview: 'LinkTaco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Bookmarking, Link Shortening, and Curated Lists.


  LinkTaco''s developer surface includes engineering blog, signup flow, and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 8.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 5.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linktaco/linktaco-2026-11-03T134914.png
security:
- kind: domain-security
  name: LinkTaco Domain Security
  slug: linktaco-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: LinkTaco Vulnerability Disclosure
  slug: linktaco-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: linktaco
tags:
- Company
- Open Source
- Bookmarking
- Link Shortening
- Curated Lists
website: https://linktaco.com/
---
