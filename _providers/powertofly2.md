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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/powertofly2/well-known/powertofly2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/powertofly2-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/powertofly2/plans/powertofly2-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powertofly2-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.powertofly.com/
- group: agent
  href: https://artifacts.apis.io/powertofly2/llms/powertofly2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powertofly2-llms.txt
- group: other
  href: https://artifacts.apis.io/powertofly2/hosts/powertofly2-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/powertofly2-hosts.yml
- group: other
  href: https://artifacts.apis.io/powertofly2/vendors/powertofly2-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/powertofly2-vendors.yml
- group: build
  href: https://artifacts.apis.io/powertofly2/packages/powertofly2-packages.yml
  title: ''
  type: SDKs
  url: packages/powertofly2-packages.yml
- group: build
  href: https://artifacts.apis.io/powertofly2/packages/powertofly2-packages.yml
  title: ''
  type: Packages
  url: packages/powertofly2-packages.yml
- group: auth
  href: https://artifacts.apis.io/powertofly2/security/powertofly2-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/powertofly2-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/powertofly2/security/powertofly2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powertofly2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powertofly.com
- group: company
  title: ''
  type: Blog
  url: https://powertofly.com/up
- group: operate
  title: ''
  type: Support
  url: https://powertofly.com/about/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/powertofly
- group: start
  title: ''
  type: SignUp
  url: https://powertofly.com/entry/signup-as-individual
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powertofly.com/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powertofly.com/about/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: powertofly.com publishes no developer docs or API reference (/api and /developers 404, no spec on the site), its GitHub org holds only three forked third-party wrappers, and the observed api.powertofly.com is an undocumented AWS API Gateway answering 403 "Missing Authentication Token" at its root.
  evidence:
  - status: 404
    url: https://powertofly.com/developers
  - status: 404
    url: https://powertofly.com/api
  - status: 404
    url: https://powertofly.com/openapi.json
  - status: 403
    url: https://api.powertofly.com/
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: PowerToFly is a global talent and career community of experts with strong women and BIPOC representation, connecting job seekers directly to hiring teams through job listings, virtual hiring events and career resources. The company is expanding into AI, offering paid AI-training opportunities in which domain experts help companies build and evaluate AI systems (PowerToFly AI). No public developer API or documentation was found on powertofly.com.
image: https://assets.rbl.ms/67112564/origin.jpg
layout: provider
modified: '2026-12-24'
name: PowerToFly
nav: Providers
network: true
overview: 'PowerToFly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Job, Recruiting, Careers, and Diversity and Inclusion.


  PowerToFly''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
plans:
- name: PowerToFly Plans Pricing
  plan_count: 2
  slug: powertofly2-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: PowerToFly Rate Limits
  slug: powertofly2-rate-limits
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 20.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.65
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PowerToFly Domain Security
  slug: powertofly2-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PowerToFly Trust Center
  slug: powertofly2-trust-center
  summary_line: SOC 2, GDPR
slug: powertofly2
tags:
- Company
- Job
- Recruiting
- Careers
- Diversity and Inclusion
- Hiring Events
- AI Training Data
website: https://powertofly.com
---
