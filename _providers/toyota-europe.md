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
  href: https://artifacts.apis.io/toyota-europe/security/toyota-europe-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/toyota-europe-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/toyota-europe/llms/toyota-europe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toyota-europe-llms.txt
- group: auth
  href: https://artifacts.apis.io/toyota-europe/well-known/toyota-europe-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toyota-europe-security.txt
- group: agent
  href: https://artifacts.apis.io/toyota-europe/well-known/toyota-europe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toyota-europe-well-known.yml
- group: other
  href: https://artifacts.apis.io/toyota-europe/hosts/toyota-europe-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toyota-europe-hosts.yml
- group: other
  href: https://artifacts.apis.io/toyota-europe/vendors/toyota-europe-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/toyota-europe-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toyota-europe.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.toyota-europe.com/news
- group: auth
  href: https://artifacts.apis.io/toyota-europe/security/toyota-europe-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toyota-europe-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toyota-europe/security/toyota-europe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toyota-europe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toyota-europe.com
created: '2026-12-25'
description: Toyota Europe is the European subsidiary of Toyota Motor Corporation, responsible for overseeing the brand’s operations, sales, and services across Europe. It focuses on delivering innovative mobility solutions, sustainable transportation, and a broad portfolio of vehicles, including Toyota, Lexus, and Gazoo Racing. The organization emphasizes safety, environmental stewardship, and customer satisfaction, offering financial services, insurance, and professional fleet solutions throughout the European market.
image: https://scene7.toyota.eu/is/image/toyotaeurope/large-logo-toyota?wid=1920&hei=1080&fit=hfit,1
layout: provider
modified: '2026-12-25'
name: Toyota Europe
nav: Providers
network: true
overview: Toyota Europe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Fleet Management, Mobility, Sustainability, and Innovation.
random_paper: 13
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 16.6
      score: 16.3
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.68
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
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
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toyota Europe Domain Security
  slug: toyota-europe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Toyota Europe Vulnerability Disclosure
  slug: toyota-europe-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: toyota-europe
tags:
- Insurance
- Fleet Management
- Mobility
- Sustainability
- Innovation
website: https://www.toyota-europe.com
---
