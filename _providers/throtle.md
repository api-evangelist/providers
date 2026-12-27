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
  href: https://artifacts.apis.io/throtle/hosts/throtle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/throtle-hosts.yml
- group: other
  href: https://artifacts.apis.io/throtle/vendors/throtle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/throtle-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.throtle.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.throtle.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.throtle.io/press
- group: other
  title: ''
  type: Leadership
  url: https://www.throtle.io/team
- group: company
  title: ''
  type: Blog
  url: https://www.throtle.io/blog
- group: auth
  href: https://artifacts.apis.io/throtle/security/throtle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/throtle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.throtle.io
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.throtle.io
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Throtle Inc. is a wholly owned subsidiary of IQVIA Inc., operating as an independent unit within IQVIA Digital. It is healthcare’s only dedicated identity provider, unifying HCP and consumer data for precise resolution, onboarding, and measurement. Throtle eliminates fragmentation and privacy risk by serving as the single source of truth that connects every identifier seamlessly, empowering marketers to target physicians and consumers with accurate, privacy‑first audience insights.
image: http://static1.squarespace.com/static/670981bb5cea7c0ea3c74cf4/t/691f5e4f7a130b4618dfce92/1763663439819/SocialShare2.png?format=1500w
layout: provider
modified: '2026-12-23'
name: Throtle
nav: Providers
network: true
overview: 'Throtle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Healthcare Marketing, Pharma, Privacy, and Identity Graph.


  Throtle''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 9.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.53
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Throtle Domain Security
  slug: throtle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: throtle
tags:
- Identity
- Healthcare Marketing
- Pharma
- Privacy
- Identity Graph
website: https://www.throtle.io
---
