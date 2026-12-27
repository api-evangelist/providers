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
- group: company
  title: ''
  type: Blog
  url: https://upandup.co/stories
- group: company
  title: ''
  type: Website
  url: https://upandup.co/
- group: operate
  title: ''
  type: Support
  url: https://upandup.zendesk.com/hc/en-us
- group: operate
  title: ''
  type: FAQ
  url: https://upandup.co/faqs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upandup.co/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upandup.co/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://app.upandup.co/user/preapproval
- group: start
  title: ''
  type: Login
  url: https://app.upandup.co/account
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/homevest
- group: agent
  href: https://artifacts.apis.io/upandup/llms/upandup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upandup-llms.txt
- group: auth
  href: https://artifacts.apis.io/upandup/security/upandup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upandup-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/upandup/terms/upandup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upandup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upandup/privacy/upandup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upandup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upandup/eligibility/upandup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upandup-eligibility.yml
created: '2026-07-17'
description: Up&Up (legal name Homevest Inc.) is a New York-based rental housing platform that lets renters build wealth while they rent. Instead of a traditional security deposit, renters contribute to an Up&Up Wallet that grows through their own contributions, a share of monthly rental profits, and appreciation in the home's value; at lease end they can buy the home, transfer the wallet to another Up&Up rental, renew, or cash out. Founded by Michael Wong, Ryan Brown, and Ben Wong, and backed by Khosla Ventures, Up&Up operates a consumer web application and a private backend at api.upandup.co, but publishes no public developer API, documentation, or SDKs.
image: https://avatars.githubusercontent.com/u/42585287?v=4
layout: provider
modified: '2026-10-06'
name: Up&Up
nav: Providers
network: true
overview: 'Up&Up is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Rentals, PropTech, and Housing.


  Up&Up''s developer surface includes engineering blog, support, FAQ, signup flow, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upandup/upandup-2026-09-02T165017.png
security:
- kind: domain-security
  name: Up&Up Domain Security
  slug: upandup-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: upandup
tags:
- Company
- Real Estate
- Rentals
- PropTech
- Housing
- Fintech
- Homeownership
website: https://upandup.co/
---
