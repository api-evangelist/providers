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
  href: https://artifacts.apis.io/zenlist/vendors/zenlist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zenlist-vendors.yml
- group: agent
  href: https://artifacts.apis.io/zenlist/llms/zenlist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenlist-llms.txt
- group: auth
  href: https://artifacts.apis.io/zenlist/well-known/zenlist-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zenlist-help-security.txt
- group: agent
  href: https://artifacts.apis.io/zenlist/well-known/zenlist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenlist-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenlist/hosts/zenlist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zenlist-hosts.yml
- group: build
  href: https://artifacts.apis.io/zenlist/integrations/zenlist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zenlist-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.zenlist.com/
- group: auth
  href: https://artifacts.apis.io/zenlist/security/zenlist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenlist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zenlist.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zenlist
- group: build
  title: ''
  type: Tools
  url: https://rules.zenlist.dev/
- group: start
  title: ''
  type: Login
  url: https://zenlist.com/app/sign-in
- group: operate
  title: ''
  type: Support
  url: https://help.zenlist.com/en/
- group: company
  title: ''
  type: Blog
  url: https://blog.zenlist.com
- group: company
  title: ''
  type: Newsroom
  url: https://enterprise.zenlist.com/press
- group: company
  title: ''
  type: Partner
  url: https://enterprise.zenlist.com/for-mlss
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenlist.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenlist.com/privacy
- group: commercial
  href: https://artifacts.apis.io/zenlist/terms/zenlist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zenlist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zenlist/eligibility/zenlist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zenlist-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zenlist/data-license/zenlist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zenlist-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://blog.zenlist.com/mcp
  - status: 200
    url: https://zenlist.com/
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Zenlist is a collaborative home-search platform for real estate agents and their clients, with MLS-level search on MLS inventory, in-app chat, listing notes, showing requests and itineraries across Mac, Windows, iOS and Android apps, and enterprise offerings for brokerages, teams and MLSs (for example the SFAR MLS mobile app). It contributes open-source RESO tooling on GitHub, including a Rust implementation of RESO RCP-19 RETS validation expressions with compliance tests, and runs a public Rules Playground (rules.zenlist.dev) for listing validation rules. Zenlist publishes no public API, developer documentation or machine-readable contract.
image: https://21517349.fs1.hubspotusercontent-na1.net/hubfs/21517349/Images%20for%20website/ZenlistBannerBig.jpg
layout: provider
modified: '2026-10-13'
name: Zenlist
nav: Providers
network: true
overview: 'Zenlist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Home Search, MLS, and RESO.


  Zenlist''s developer surface includes documentation, tooling, support, engineering blog, and 17 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 19.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.33
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 19.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zenlist/zenlist-2026-11-03T150455.png
security:
- kind: domain-security
  name: Zenlist Domain Security
  slug: zenlist-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: zenlist
tags:
- Company
- Real Estate
- Home Search
- MLS
- RESO
- Brokerage Software
website: https://zenlist.com/
---
