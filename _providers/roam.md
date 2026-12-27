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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.withroam.com/
- group: company
  title: ''
  type: Blog
  url: https://www.withroam.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.withroam.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.withroam.com/faq
- group: start
  title: ''
  type: GettingStarted
  url: https://www.withroam.com/how-it-works
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withroam.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withroam.com/privacy
- group: agent
  href: https://artifacts.apis.io/roam/llms/roam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roam-llms.txt
- group: agent
  href: https://artifacts.apis.io/roam/well-known/roam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roam-well-known.yml
- group: auth
  href: https://artifacts.apis.io/roam/well-known/roam-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roam-security.txt
- group: auth
  href: https://artifacts.apis.io/roam/security/roam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roam-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/roam/security/roam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roam-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.withroam.com/.well-known/security.txt
created: '2026-07-17'
description: Roam (withroam.com) is a nationwide assumable-mortgage marketplace that helps homebuyers and sellers transact on homes carrying low-rate, legally assumable FHA and VA loans. A qualified buyer can take over a seller's existing mortgage, inheriting the original interest rate, remaining balance, and terms, which in a 6%+ market against sellers' 2-3% loans can save buyers hundreds of thousands in interest. Roam manages the end-to-end assumption process from buyer qualification and lender coordination through paperwork and a 45-day close, and offers proprietary secondary financing so buyers can put as little as 5% down. It is a proptech company backed by Fifth Wall and IVP. Roam publishes no public developer API; this profile captures its public web, security, and llms.txt surface.
image: https://www.withroam.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Roam
nav: Providers
network: true
overview: 'Roam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Mortgage, and Assumable Mortgage.


  Roam''s developer surface includes engineering blog, support, FAQ, getting-started guide, and 9 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 6.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roam/roam-2026-09-02T153957.png
security:
- kind: domain-security
  name: Roam Domain Security
  slug: roam-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Roam Vulnerability Disclosure
  slug: roam-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roam
tags:
- Company
- PropTech
- Real Estate
- Mortgage
- Assumable Mortgage
- FHA
- VA Loan
- Fintech
- Marketplace
- Home Buying
website: https://www.withroam.com/
---
