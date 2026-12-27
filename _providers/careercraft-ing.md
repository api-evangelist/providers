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
- group: agent
  href: https://artifacts.apis.io/careercraft-ing/llms/careercraft-ing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/careercraft-ing-llms.txt
- group: other
  href: https://artifacts.apis.io/careercraft-ing/hosts/careercraft-ing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careercraft-ing-hosts.yml
- group: other
  href: https://artifacts.apis.io/careercraft-ing/vendors/careercraft-ing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careercraft-ing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://careercraft.ing/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careercraft.ing/privacy
- group: start
  title: ''
  type: Login
  url: https://app.careercraft.ing/auth/login
- group: company
  title: ''
  type: Blog
  url: https://careercraft.ing/blog
- group: auth
  href: https://artifacts.apis.io/careercraft-ing/security/careercraft-ing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careercraft-ing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careercraft.ing/
- group: commercial
  href: https://artifacts.apis.io/careercraft-ing/terms/careercraft-ing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/careercraft-ing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/careercraft-ing/privacy/careercraft-ing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careercraft-ing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/careercraft-ing/eligibility/careercraft-ing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/careercraft-ing-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://careercraft.ing/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: careercraft.ing helps engineers capture work wins, structure impact, and turn forgotten contributions into review-ready career evidence. It provides a platform to document invisible work, quantify impact, and own career history, offering tools for career growth and employer verification.
image: https://careercraft.ing/images/social/og-default.png
layout: provider
modified: '2026-11-03'
name: Careercraft
nav: Providers
network: true
overview: 'Careercraft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Careers, Engineering, Portfolio, Impact, and Software-as-a-Service.


  Careercraft''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.67
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Careercraft Domain Security
  slug: careercraft-ing-domain-security
  summary_line: TLSv1.3
slug: careercraft-ing
tags:
- Careers
- Engineering
- Portfolio
- Impact
- Software-as-a-Service
website: https://careercraft.ing/
---
