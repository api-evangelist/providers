---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/rpscripts-net/security/rpscripts-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/rpscripts-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rpscripts-net/authentication/rpscripts-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rpscripts-net-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rpscripts-net/llms/rpscripts-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rpscripts-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/rpscripts-net/well-known/rpscripts-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rpscripts-net-security.txt
- group: agent
  href: https://artifacts.apis.io/rpscripts-net/well-known/rpscripts-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rpscripts-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/rpscripts-net/hosts/rpscripts-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rpscripts-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/rpscripts-net/vendors/rpscripts-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rpscripts-net-vendors.yml
- group: build
  href: https://artifacts.apis.io/rpscripts-net/packages/rpscripts-net-packages.yml
  title: ''
  type: SDKs
  url: packages/rpscripts-net-packages.yml
- group: build
  href: https://artifacts.apis.io/rpscripts-net/packages/rpscripts-net-packages.yml
  title: ''
  type: Packages
  url: packages/rpscripts-net-packages.yml
- group: start
  title: ''
  type: Login
  url: https://rpscripts.net/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rpScripts
- group: start
  title: ''
  type: GettingStarted
  url: https://rpscripts.net/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/rpscripts-net/security/rpscripts-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rpscripts-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rpscripts-net/security/rpscripts-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rpscripts-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rpscripts.net/
- group: docs
  title: ''
  type: Documentation
  url: https://rpscripts.net/docs/
- group: company
  title: ''
  type: Blog
  url: https://rpscripts.net/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rpscripts.net/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rpscripts.net/terms-and-conditions/
- group: other
  title: ''
  type: Imprint
  url: https://rpscripts.net/imprint/
created: '2026-11-24'
description: RPScripts provides a marketplace for FiveM scripts, mods, and assets for ESX, QBCore, and Qbox servers. It offers a range of server templates, scripts, MLOs, and tools, with options to purchase, download free assets, and receive technical guarantees. The site includes documentation, a blog, and support resources for server owners and developers.
image: https://rpscripts.net/og-default.png
layout: provider
modified: '2026-11-24'
name: RPScripts
nav: Providers
network: true
overview: 'RPScripts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Gaming, FiveM, Scripts, and Mods.


  RPScripts'' developer surface includes authentication, getting-started guide, documentation, engineering blog, and 16 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 22.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.56
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RPScripts Authentication
  slug: rpscripts-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RPScripts Domain Security
  slug: rpscripts-net-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: RPScripts Vulnerability Disclosure
  slug: rpscripts-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rpscripts-net
tags:
- Marketplace
- Gaming
- FiveM
- Scripts
- Mods
website: https://rpscripts.net/
---
