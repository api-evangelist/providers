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
  href: https://artifacts.apis.io/betaworks-com/hosts/betaworks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betaworks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/betaworks-com/vendors/betaworks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betaworks-com-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.betaworks.com/team
- group: auth
  href: https://artifacts.apis.io/betaworks-com/security/betaworks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betaworks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.betaworks.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.betaworks.com/privacy-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.betaworks.com/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Betaworks is a venture-backed startup founded in 2008 that builds and invests in creator‑focused products and services. The company runs AI‑focused camps, supports a portfolio of innovative companies, and publishes content about emerging technology, AI, and product development. Its public site showcases events, a blog, and a list of companies it backs, reflecting a community‑centric approach to building the future of the internet.
image: https://cdn.prod.website-files.com/6022fac80367ca7c9121c178/65822fd56fc4afa2f472cd76_Betaworks_opengraph.jpg
layout: provider
modified: '2026-12-10'
name: Betaworks
nav: Providers
network: true
overview: Betaworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Venture, Startups, Technology, and Artificial Intelligence.
random_paper: 22
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 6.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.43
  coverage:
    artifact_dirs: 5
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
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Betaworks Domain Security
  slug: betaworks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: betaworks-com
tags:
- Company
- Venture
- Startups
- Technology
- Artificial Intelligence
website: https://www.betaworks.com/
---
