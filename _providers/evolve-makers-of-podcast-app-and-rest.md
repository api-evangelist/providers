---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/evolve-makers-of-podcast-app-and-rest/plans/evolve-makers-of-podcast-app-and-rest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evolve-makers-of-podcast-app-and-rest-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/evolve-makers-of-podcast-app-and-rest/hosts/evolve-makers-of-podcast-app-and-rest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evolve-makers-of-podcast-app-and-rest-hosts.yml
- group: other
  href: https://artifacts.apis.io/evolve-makers-of-podcast-app-and-rest/vendors/evolve-makers-of-podcast-app-and-rest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evolve-makers-of-podcast-app-and-rest-vendors.yml
- group: auth
  href: https://artifacts.apis.io/evolve-makers-of-podcast-app-and-rest/security/evolve-makers-of-podcast-app-and-rest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evolve-makers-of-podcast-app-and-rest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getrest.app
- group: company
  title: ''
  type: About
  url: https://getrest.app/about
- group: company
  title: ''
  type: Blog
  url: https://getrest.app/blog
- group: operate
  title: ''
  type: Support
  url: https://getrest.app/help
- group: start
  title: ''
  type: GettingStarted
  url: https://getrest.app/help/category/getting-started
- group: company
  title: ''
  type: Newsroom
  url: https://getrest.app/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getrest.app/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getrest.app/termsofservice
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getrest-app/
created: '2026-12-15'
description: Evolve Global, Inc. (Y Combinator-backed; listed as Evolve, makers of Podcast App & Rest) builds consumer mobile apps. Its current flagship, Rest, is an AI sleep protocol app built with Dr. Ashley Mason (UCSF) that applies proven behavioral methods (CBT-I) to help people fall asleep faster, stay asleep longer and wake up restored, with offerings for individuals, clinicians and companies. The company also makes Podcast App for iOS. No public developer API is published.
image: https://framerusercontent.com/assets/WnT7RYlDnbcTVRlC8K0gEKjfEcM.png
layout: provider
modified: '2026-12-16'
name: Evolve Global
nav: Providers
network: true
overview: 'Evolve Global is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sleep, Digital Health, Mobile App, and Consumer.


  Evolve Global''s developer surface includes engineering blog, support, getting-started guide, and 10 more developer resources.'
plans:
- name: Evolve Global Plans Pricing
  plan_count: 2
  slug: evolve-makers-of-podcast-app-and-rest-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: Evolve Global Rate Limits
  slug: evolve-makers-of-podcast-app-and-rest-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 15.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.6
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Evolve Global Domain Security
  slug: evolve-makers-of-podcast-app-and-rest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evolve-makers-of-podcast-app-and-rest
tags:
- Company
- Sleep
- Digital Health
- Mobile App
- Consumer
- Podcasts
- Y Combinator
website: https://getrest.app
---
