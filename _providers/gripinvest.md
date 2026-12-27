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
- group: start
  title: ''
  type: Login
  url: https://www.gripinvest.in/login
- group: company
  title: ''
  type: Blog
  url: https://www.gripinvest.in/blog
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.gripinvest.in/
- group: other
  href: https://artifacts.apis.io/gripinvest/hosts/gripinvest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gripinvest-hosts.yml
- group: auth
  href: https://artifacts.apis.io/gripinvest/security/gripinvest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gripinvest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gripinvest.in
coverage:
  checked: '2026-12-22'
  detail: Company website provides only corporate information with no developer portal or API documentation.
  evidence:
  - status: 200
    url: https://www.gripinvest.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: Gripinvest is a venture capital firm that invests in early-stage technology startups, providing capital and strategic support to help founders scale their businesses. The firm focuses on sectors such as fintech, healthtech, and SaaS, aiming to generate high returns for its investors while fostering innovation. Gripinvest operates primarily in India, offering a platform for investors to diversify their portfolios through curated investment opportunities in promising startups.
image: https://gi-strapi.s3.ap-south-1.amazonaws.com/OG_TAG_I_Mage_1_b0fe1998fd.png
layout: provider
modified: '2026-12-02'
name: Gripinvest
nav: Providers
network: true
overview: 'Gripinvest is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Investment, Startups, Fintech, and Health Tech.


  Gripinvest''s developer surface includes engineering blog, documentation, and 4 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 9.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.2
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gripinvest/gripinvest-2026-12-08T213333.png
security:
- kind: domain-security
  name: Gripinvest Domain Security
  slug: gripinvest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gripinvest
tags:
- Venture Capital
- Investment
- Startups
- Fintech
- Health Tech
website: https://www.gripinvest.in
---
