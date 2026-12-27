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
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/gethuman/security/gethuman-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gethuman-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/gethuman/llms/gethuman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gethuman-llms.txt
- group: auth
  href: https://artifacts.apis.io/gethuman/well-known/gethuman-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gethuman-security.txt
- group: agent
  href: https://artifacts.apis.io/gethuman/well-known/gethuman-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gethuman-well-known.yml
- group: other
  href: https://artifacts.apis.io/gethuman/hosts/gethuman-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gethuman-hosts.yml
- group: other
  href: https://artifacts.apis.io/gethuman/vendors/gethuman-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gethuman-vendors.yml
- group: build
  href: https://artifacts.apis.io/gethuman/packages/gethuman-packages.yml
  title: ''
  type: SDKs
  url: packages/gethuman-packages.yml
- group: build
  href: https://artifacts.apis.io/gethuman/packages/gethuman-packages.yml
  title: ''
  type: Packages
  url: packages/gethuman-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://gethuman.com/customer-service/Register-com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethuman.com/about/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://gethuman.com/about/press
- group: other
  title: ''
  type: Leadership
  url: https://gethuman.com/about/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gethuman
- group: auth
  href: https://artifacts.apis.io/gethuman/security/gethuman-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gethuman-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gethuman/security/gethuman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gethuman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gethuman.com
coverage:
  checked: '2026-12-03'
  detail: GetHuman provides a website but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://gethuman.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: GetHuman provides a platform that helps consumers and businesses resolve customer service issues quickly by connecting callers with live agents, offering call‑back services, and providing detailed company contact information. The service aggregates contact numbers, phone support options, and troubleshooting guides, enabling users to bypass long hold times and reach the right department efficiently. Founded to improve the customer experience, GetHuman leverages a searchable database of company support details and integrates with various communication channels to streamline problem resolution for a wide range of industries.
image: https://gethuman.com/img/logo/logo-500-name.webp
layout: provider
modified: '2026-12-02'
name: GetHuman
nav: Providers
network: true
overview: 'GetHuman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Service, Communications, and Support Tools.


  GetHuman''s developer surface includes signup flow and 15 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gethuman/gethuman-2026-12-08T212100.png
security:
- kind: domain-security
  name: GetHuman Domain Security
  slug: gethuman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GetHuman Vulnerability Disclosure
  slug: gethuman-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gethuman
tags:
- Company
- Customer Service
- Communications
- Support Tools
website: https://gethuman.com
---
