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
  href: https://artifacts.apis.io/vyriad/hosts/vyriad-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vyriad-hosts.yml
- group: other
  href: https://artifacts.apis.io/vyriad/vendors/vyriad-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vyriad-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vyriad.com/news/news-releases/
- group: other
  title: ''
  type: Leadership
  url: https://vyriad.com/about/management/
- group: auth
  href: https://artifacts.apis.io/vyriad/security/vyriad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vyriad-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vyriad.com/
- group: operate
  title: ''
  type: Support
  url: https://vyriad.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://vyriad.com/about/press-releases/
- group: company
  title: ''
  type: Careers
  url: https://vyriad.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vyriad
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/VyriadMN
coverage:
  checked: '2026-12-24'
  detail: Vyriad is a clinical-stage virus-platform biotech whose vyriad.com WordPress site carries no developer docs, API reference or published contract; the only machine surface is the stock WordPress /wp-json/ CMS endpoint, which is not a Vyriad API, and /openapi.json returns 404.
  evidence:
  - status: 200
    url: https://vyriad.com/
  - status: 404
    url: https://vyriad.com/openapi.json
  - status: 200
    url: https://vyriad.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-12-24'
description: Vyriad is a Rochester, Minnesota biotechnology company that engineers targeted, efficient and stable virus platforms for durable in vivo gene therapies, genome editing and oncolytic virotherapies. Its platforms include G-link proteins, in vivo delivery platforms and oncolytic VSV and measles virus platforms, developed alongside clinical programs and partnerships. The company publishes a corporate website only; no public developer API, documentation or developer portal was found.
image: https://vyriad.com/wp-content/uploads/2024/04/VyriadFavicon.png
layout: provider
modified: '2026-12-24'
name: Vyriad
nav: Providers
network: true
overview: 'Vyriad is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Gene Therapy, Oncolytic Virotherapy, and Genome Editing.


  Vyriad''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 6.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vyriad Domain Security
  slug: vyriad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vyriad
tags:
- Company
- Biotechnology
- Gene Therapy
- Oncolytic Virotherapy
- Genome Editing
- Life Sciences
- Healthcare
website: https://vyriad.com/
---
