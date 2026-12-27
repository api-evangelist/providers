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
- group: company
  title: ''
  type: Blog
  url: https://www.passes.com/blog
- group: company
  title: ''
  type: Website
  url: https://passes.com
- group: operate
  title: ''
  type: Support
  url: https://www.passes.com/help
- group: start
  title: ''
  type: SignUp
  url: https://www.passes.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.passes.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.passes.com/term
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.passes.com/privacy
- group: agent
  href: https://artifacts.apis.io/passes/llms/passes-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/passes-llms.txt
- group: agent
  href: https://artifacts.apis.io/passes/well-known/passes-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/passes-well-known.yml
- group: auth
  href: https://artifacts.apis.io/passes/well-known/passes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/passes-security.txt
- group: auth
  href: https://artifacts.apis.io/passes/security/passes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/passes-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.passes.com/help/bugs
- group: auth
  href: https://artifacts.apis.io/passes/security/passes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/passes-domain-security.yml
- group: other
  href: https://artifacts.apis.io/passes/privacy/passes-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/passes-privacy-policy.yml
created: '2026-07-17'
description: Passes is a creator monetization and accelerator platform founded in 2022 by Lucy Guo and headquartered in Los Angeles. Creators use Passes to build direct, paid relationships with their audiences through subscriptions, paid DMs, livestreams, one-on-one video calls, merchandise, automated message sequences, and instant payouts, while keeping 90% of what they earn. Backed by Bond Capital and Multicoin Capital, the company rebranded in 2026 as a creator accelerator. Passes does not currently publish a public developer API; this profile captures its real public web surface — llms.txt, security.txt, mobile deep-link association files, and domain-security posture — harvested by the API Evangelist enrichment pipeline.
image: https://www.passes.com/assets/open-graph/1200x630.png
layout: provider
modified: '2026-10-06'
name: Passes
nav: Providers
network: true
overview: 'Passes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Creators, Creator Economy, Monetization, and Subscription.


  Passes'' developer surface includes engineering blog, support, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 19.5
      score: 17.6
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/passes/passes-2026-08-07T191536.png
security:
- kind: domain-security
  name: Passes Domain Security
  slug: passes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Passes Vulnerability Disclosure
  slug: passes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: passes
tags:
- Company
- Creators
- Creator Economy
- Monetization
- Subscription
- Payments
- Content
- Social Media
website: https://passes.com
---
