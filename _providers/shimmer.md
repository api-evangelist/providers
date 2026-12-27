---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://app.shimmer.care/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/shimmer/security/shimmer-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shimmer-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/shimmer/plans/shimmer-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shimmer-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/shimmer/well-known/shimmer-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shimmer-app-security.txt
- group: agent
  href: https://artifacts.apis.io/shimmer/well-known/shimmer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shimmer-well-known.yml
- group: other
  href: https://artifacts.apis.io/shimmer/hosts/shimmer-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shimmer-hosts.yml
- group: other
  href: https://artifacts.apis.io/shimmer/vendors/shimmer-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shimmer-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shimmer/security/shimmer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shimmer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shimmer.care
- group: company
  title: ''
  type: Blog
  url: https://www.shimmer.care/blog
- group: other
  title: ''
  type: Leadership
  url: https://www.shimmer.care/team
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shimmer.care/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shimmer.care/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shimmer.care/cost
- group: start
  title: ''
  type: Login
  url: https://app.shimmer.care/login
- group: start
  title: ''
  type: SignUp
  url: https://app.shimmer.care/intake?product=coaching
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shimmer-care/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.shimmer.care/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://www.shimmer.care/privacy
coverage:
  checked: '2026-12-23'
  detail: Shimmer is a consumer ADHD coaching service whose site links only to a member web app (app.shimmer.care) and offers no developer docs, API host or SDKs; www.shimmer.care/developers and /api return 404 and api.shimmer.care does not resolve.
  evidence:
  - status: 200
    url: https://www.shimmer.care/
  - status: 404
    url: https://www.shimmer.care/developers
  - status: 404
    url: https://www.shimmer.care/api
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Shimmer (Shimmer, Inc., shimmer.care) is a Y Combinator-backed ADHD coaching platform offering virtual 1:1 coaching with certified ADHD coaches, text access between sessions, daily body-doubling sessions, learning journeys, teen coaching, a clinician referral program and Indy, an AI-assisted ADHD copilot app. It publishes no public API, developer documentation or SDKs.
image: https://cdn.prod.website-files.com/5fd53aee74de0344a4307aad/68f2ce2c54ad826d6ae3ff54_shimmer-home-meta.jpg
layout: provider
modified: '2026-12-23'
name: Shimmer
nav: Providers
network: true
overview: 'Shimmer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ADHD, Coaching, Mental Health, and Digital Health.


  Shimmer''s developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Shimmer Plans Pricing
  plan_count: 1
  slug: shimmer-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 12.1
      score: 22.3
      weight: 0.15
    base: 18.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shimmer Domain Security
  slug: shimmer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shimmer Vulnerability Disclosure
  slug: shimmer-vulnerability-disclosure
  summary_line: contact published
slug: shimmer
tags:
- Company
- ADHD
- Coaching
- Mental Health
- Digital Health
- Consumer Health
- Artificial Intelligence
website: https://shimmer.care
---
