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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hownow/llms/hownow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hownow-llms.txt
- group: agent
  href: https://artifacts.apis.io/hownow/well-known/hownow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hownow-well-known.yml
- group: other
  href: https://artifacts.apis.io/hownow/hosts/hownow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hownow-hosts.yml
- group: other
  href: https://artifacts.apis.io/hownow/vendors/hownow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hownow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hownow.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hownow.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hownow.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://hownow.com/guides
- group: company
  title: ''
  type: Blog
  url: https://hownow.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://hownow.com/solution/onboarding
- group: auth
  href: https://artifacts.apis.io/hownow/security/hownow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hownow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hownow/security/hownow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hownow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hownow.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://hownow.com
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: HowNow provides an AI‑powered learning and upskilling platform for enterprises, offering products such as Learn, Plus, and Cue to deliver expert content, performance support, and skill development. The platform integrates with tools like Microsoft Teams, Slack, and Chrome, and emphasizes compliance, onboarding, and leadership development through AI‑driven experiences.
image: https://cdn.prod.website-files.com/646bb0b0d48c3722bf621e02/6b1172410b5559096b98b95b_og-home.jpg
layout: provider
modified: '2026-12-03'
name: HowNow
nav: Providers
network: true
overview: 'HowNow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Learning, Upskilling, Artificial Intelligence, Enterprise, and Platform.


  HowNow''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 9 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 17.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.38
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hownow/hownow-2026-12-08T215201.png
security:
- kind: domain-security
  name: HowNow Domain Security
  slug: hownow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HowNow Trust Center
  slug: hownow-trust-center
  summary_line: trust center published
slug: hownow
tags:
- Learning
- Upskilling
- Artificial Intelligence
- Enterprise
- Platform
website: https://hownow.com
---
