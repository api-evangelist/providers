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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/feldy/plans/feldy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feldy-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/feldy/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/feldy/llms/feldy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feldy-llms.txt
- group: other
  href: https://artifacts.apis.io/feldy/a2a/feldy-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/feldy-a2a.yml
- group: agent
  href: https://artifacts.apis.io/feldy/well-known/feldy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feldy-well-known.yml
- group: other
  href: https://artifacts.apis.io/feldy/hosts/feldy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feldy-hosts.yml
- group: other
  href: https://artifacts.apis.io/feldy/vendors/feldy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feldy-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: auth
  href: https://artifacts.apis.io/feldy/security/feldy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feldy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feldy.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feldy.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feldy.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://feldy.ai/prcing/ai-platform-pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://feldy.ai/prcing/pricing-measurement
- group: operate
  title: ''
  type: Support
  url: https://feldy.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://app.feldy.ai/auth/jwt/register/
- group: start
  title: ''
  type: Login
  url: https://app.feldy.ai/auth/jwt/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feldy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feldy.ai/privacy-policy
created: '2026-12-16'
description: Feldy (Feldy AI) is field-first AI software for property and field-service work. Its mobile field app captures photos, videos, voice notes, AI job walkthroughs and exterior/interior 3D scans at the jobsite, and its web platform turns that capture into structured job data, measurements, AI estimates, signed proposals, job completion reports and measurement reports. It serves roofing, painting, cleaning, landscaping, flooring, tree care, restoration, handyman and general contracting businesses. Feldy is backed by Y Combinator.
image: https://framerusercontent.com/images/2JyQj0V2gFNJytWPiQTabctbEmM.png
layout: provider
modified: '2026-12-16'
name: Feldy
nav: Providers
network: true
overview: 'Feldy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Field Service Management, Estimating, and Construction.


  Feldy''s developer surface includes documentation, getting-started guide, pricing, support, signup flow, and 14 more developer resources.'
plans:
- name: Feldy Plans Pricing
  plan_count: 4
  slug: feldy-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Feldy Rate Limits
  slug: feldy-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 25.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.47
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.5
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Feldy Domain Security
  slug: feldy-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: feldy
  slug: feldy-feldy
  url: https://artifacts.apis.io/feldy/skills/feldy-feldy.md
slug: feldy
tags:
- Company
- Artificial Intelligence
- Field Service Management
- Estimating
- Construction
- 3D Scanning
- Measurements
- Contractors
website: https://feldy.ai
---
