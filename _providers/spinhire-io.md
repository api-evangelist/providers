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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://spinhire.io
  baseurl_source: declared
  description: Open index of iGaming jobs API
  name: SpinHire API
  slug: spinhire-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/spinhire-io/llms/spinhire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spinhire-io-llms.txt
- group: other
  href: https://artifacts.apis.io/spinhire-io/hosts/spinhire-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spinhire-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/spinhire-io/vendors/spinhire-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spinhire-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spinhire.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spinhire.io/privacy.html
- group: start
  title: ''
  type: Login
  url: https://spinhire.io/login
- group: company
  title: ''
  type: Blog
  url: https://spinhire.io/blog/vip-manager
- group: auth
  href: https://artifacts.apis.io/spinhire-io/security/spinhire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spinhire-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spinhire.io/
created: '2026-11-25'
description: SpinHire is a recruiting platform dedicated to the iGaming industry, offering a job board with over 10,700 live positions from 600+ companies worldwide. It connects job seekers and employers across casino, betting, game development, affiliate, and payment sectors, providing detailed job listings, company profiles, and industry news. The service emphasizes privacy compliance with GDPR and offers tools for both candidates and recruiters to manage applications and hiring processes efficiently.
image: https://spinhire.io/img/og-cover.jpg?v=2
layout: provider
modified: '2026-11-25'
name: SpinHire
nav: Providers
network: true
overview: 'SpinHire publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include iGaming, Recruiting, Job, Casinos, and Betting.


  SpinHire''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 24.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 0.0
    contract_quality: 40.7
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SpinHire Domain Security
  slug: spinhire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spinhire-io
tags:
- iGaming
- Recruiting
- Job
- Casinos
- Betting
website: https://spinhire.io/
---
