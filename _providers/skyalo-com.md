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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://skyalo.com/vulnerability-disclosure
- group: agent
  href: https://artifacts.apis.io/skyalo-com/llms/skyalo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skyalo-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/skyalo-com/well-known/skyalo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skyalo-com-security.txt
- group: agent
  href: https://artifacts.apis.io/skyalo-com/well-known/skyalo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skyalo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/skyalo-com/hosts/skyalo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skyalo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/skyalo-com/vendors/skyalo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skyalo-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/skyalo-com/security/skyalo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skyalo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skyalo-com/security/skyalo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skyalo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skyalo.com/
- group: company
  title: ''
  type: Blog
  url: https://skyalo.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skyalo.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skyalo.com/en/privacy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://skyalo.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Skyalo provides eSIM mobile data plans for travelers, allowing instant activation of internet service in over 200 countries without roaming fees. Customers purchase a plan online, receive a QR code by email, and activate the eSIM on compatible iPhone, Android or other eSIM‑enabled devices. The service targets individuals traveling abroad who need mobile internet.
layout: provider
modified: '2026-11-24'
name: Skyalo
nav: Providers
network: true
overview: 'Skyalo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include eSIM, Mobile Data, Travel, and Digital SIM.


  Skyalo''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 5.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.16
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Skyalo Domain Security
  slug: skyalo-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skyalo Vulnerability Disclosure
  slug: skyalo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skyalo-com
tags:
- eSIM
- Mobile Data
- Travel
- Digital SIM
website: https://skyalo.com/
---
