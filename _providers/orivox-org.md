---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/orivox-org/plans/orivox-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orivox-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/orivox-org/llms/orivox-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orivox-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/orivox-org/well-known/orivox-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orivox-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/orivox-org/hosts/orivox-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orivox-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/orivox-org/vendors/orivox-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orivox-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orivox.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orivox.org/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orivox.org/subscriptions/plans
- group: start
  title: ''
  type: Login
  url: https://orivox.org/login
- group: auth
  href: https://artifacts.apis.io/orivox-org/security/orivox-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orivox-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orivox.org/
coverage:
  detail: Orivox provides a website builder but offers no public developer API or documentation.
  evidence:
  - status: 200
    url: https://orivox.org/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: Orivox is an AI-powered website builder that creates real, hosted websites from a single sentence description. Users can generate and edit their site simply by asking, with a free account and no credit card required. The platform aims to simplify web presence for businesses and individuals, offering instant site creation and ongoing updates through natural language commands.
image: https://orivox.pro/og-image.png
layout: provider
modified: '2026-11-20'
name: Orivox
nav: Providers
network: true
overview: 'Orivox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Website Builder, No-Code, Managed Hosting, Domain connection, and SEO Optimization.


  Orivox''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: Orivox Plans Pricing
  plan_count: 3
  slug: orivox-org-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Orivox Domain Security
  slug: orivox-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: orivox-org
tags:
- AI Website Builder
- No-Code
- Managed Hosting
- Domain connection
- SEO Optimization
- Business websites
website: https://orivox.org/
---
