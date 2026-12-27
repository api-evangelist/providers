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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Guides and documentation for eSIM Kenya covering travel eSIM plans, providers, and usage.
  name: eSIMKenya Guides
  slug: esimkenya-guides
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/esimkenya-com/plans/esimkenya-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/esimkenya-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/esimkenya-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/esimkenya-com/security/esimkenya-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/esimkenya-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/esimkenya-com/llms/esimkenya-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/esimkenya-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/esimkenya-com/well-known/esimkenya-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/esimkenya-com-security.txt
- group: agent
  href: https://artifacts.apis.io/esimkenya-com/well-known/esimkenya-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/esimkenya-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/esimkenya-com/hosts/esimkenya-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/esimkenya-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/esimkenya-com/vendors/esimkenya-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/esimkenya-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://esimkenya.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://esimkenya.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://esimkenya.com/guides
- group: company
  title: ''
  type: Blog
  url: https://esimkenya.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://esimkenya.com/guides/dual-sim-setup-kenya
- group: auth
  href: https://artifacts.apis.io/esimkenya-com/security/esimkenya-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/esimkenya-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/esimkenya-com/security/esimkenya-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/esimkenya-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://esimkenya.com/
created: '2026-11-07'
description: eSIMKenya provides a guide and comparison of travel eSIM plans for Kenya, offering detailed information on providers, data packages, coverage, and practical tips for tourists. The site helps users choose the best eSIM for their Kenyan trips, covering network options, pricing, and activation instructions, ensuring a smooth connectivity experience while traveling.
image: https://esimkenya.com/assets/brand/og-social-banner.svg
layout: provider
modified: '2026-11-07'
name: eSIMKenya
nav: Providers
network: true
overview: 'eSIMKenya is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Kenya, Travel, and Telecommunications.


  eSIMKenya''s developer surface includes documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: eSIMKenya Plans Pricing
  plan_count: 28
  slug: esimkenya-com-plans-pricing
random_paper: 10
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 20.4
      score: 16.8
      weight: 0.15
    base: 23.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.62
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 29.5
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - kenya
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eSIMKenya Domain Security
  slug: esimkenya-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: eSIMKenya Vulnerability Disclosure
  slug: esimkenya-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: esimkenya-com
tags:
- Company
- eSIM
- Kenya
- Travel
- Telecommunications
- guide
website: https://esimkenya.com/
---
