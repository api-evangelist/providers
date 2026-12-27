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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/fairphone/security/fairphone-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fairphone-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fairphone/llms/fairphone-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fairphone-llms.txt
- group: auth
  href: https://artifacts.apis.io/fairphone/well-known/fairphone-us-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairphone-us-security.txt
- group: auth
  href: https://artifacts.apis.io/fairphone/well-known/fairphone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairphone-security.txt
- group: auth
  href: https://artifacts.apis.io/fairphone/well-known/fairphone-fairphone-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fairphone-fairphone-security.txt
- group: agent
  href: https://artifacts.apis.io/fairphone/well-known/fairphone-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fairphone-well-known.yml
- group: other
  href: https://artifacts.apis.io/fairphone/hosts/fairphone-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fairphone-hosts.yml
- group: other
  href: https://artifacts.apis.io/fairphone/vendors/fairphone-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fairphone-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.fairphone.com/team
- group: auth
  href: https://artifacts.apis.io/fairphone/security/fairphone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fairphone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fairphone/security/fairphone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fairphone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fairphone.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fairphone.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.fairphone.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://www.fairphone.com/web/login
- group: company
  title: ''
  type: Newsroom
  url: https://www.fairphone.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.fairphone.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fairphone.com/legal/terms-and-conditions-for-fairphone-website-usage/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fairphone
coverage:
  checked: '2026-11-24'
  detail: Fairphone sells modular phones from fairphone.com with no developer portal, API docs, OpenAPI or llms.txt; the only machine endpoint seen, support.fairphone.com/mcp (401), is the hosted help-center platform, not a Fairphone API.
  evidence:
  - status: 404
    url: https://www.fairphone.com/llms.txt
  - status: 401
    url: https://support.fairphone.com/mcp
  - status: 200
    url: https://fairphone.com/
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Fairphone is an Amsterdam-based social enterprise that designs and sells modular, repairable smartphones, earbuds and spare parts with a focus on fair materials and long software support. It runs an online shop, a community forum, a support help center and publishes device source code via GitHub and a public Gerrit; it does not operate a public developer API program.
image: https://kinlane-productions.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-11-24'
name: Fairphone
nav: Providers
network: true
overview: 'Fairphone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Smartphones, Hardware, Consumer Electronics, and Sustainability.


  Fairphone''s developer surface includes getting-started guide, support, and 17 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fairphone Domain Security
  slug: fairphone-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fairphone Vulnerability Disclosure
  slug: fairphone-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fairphone
tags:
- Company
- Smartphones
- Hardware
- Consumer Electronics
- Sustainability
- Repairability
website: https://fairphone.com/
---
