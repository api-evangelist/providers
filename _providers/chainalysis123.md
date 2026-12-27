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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/chainalysis123/llms/chainalysis123-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chainalysis123-llms.txt
- group: auth
  href: https://artifacts.apis.io/chainalysis123/well-known/chainalysis123-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chainalysis123-status-security.txt
- group: agent
  href: https://artifacts.apis.io/chainalysis123/well-known/chainalysis123-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chainalysis123-well-known.yml
- group: other
  href: https://artifacts.apis.io/chainalysis123/hosts/chainalysis123-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chainalysis123-hosts.yml
- group: other
  href: https://artifacts.apis.io/chainalysis123/vendors/chainalysis123-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chainalysis123-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chainalysis.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chainalysis.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.chainalysis.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.chainalysis.com/blog/
- group: auth
  href: https://artifacts.apis.io/chainalysis123/security/chainalysis123-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainalysis123-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chainalysis.com
- group: other
  href: https://artifacts.apis.io/chainalysis123/privacy/chainalysis123-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chainalysis123-privacy-policy.yml
coverage:
  checked: '2026-10-08'
  detail: API host https://api.chainalysis.com returns HTTP 410 with no OpenAPI spec.
  evidence:
  - status: 410
    url: https://api.chainalysis.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Chainalysis123 is a leading blockchain data platform providing investigative, compliance, and analytics solutions for law enforcement, financial institutions, and businesses. It offers tools such as Reactor, Wallet Scan, KYT monitoring, and AI-driven agents to trace crypto transactions, assess risk, and prevent fraud across the cryptocurrency ecosystem.
image: https://www.chainalysis.com/wp-content/uploads/2025/02/meta-image-chainalysis.jpg
layout: provider
modified: '2026-10-07'
name: Chainalysis123
nav: Providers
network: true
overview: 'Chainalysis123 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain Analytics, Crypto Compliance, Investigations, Financial Institutions, and Law Enforcement.


  Chainalysis123''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 20.6
      score: 18.2
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 18.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainalysis123/chainalysis123-2026-11-03T123829.png
security:
- kind: domain-security
  name: Chainalysis123 Domain Security
  slug: chainalysis123-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: chainalysis123
tags:
- Blockchain Analytics
- Crypto Compliance
- Investigations
- Financial Institutions
- Law Enforcement
- Exchange
- Security
- Data Solutions
website: https://www.chainalysis.com
---
