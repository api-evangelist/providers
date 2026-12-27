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
    agent_skills: partial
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/achriom-com/plans/achriom-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/achriom-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/achriom-com/llms/achriom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/achriom-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/achriom-com/well-known/achriom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/achriom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/achriom-com/hosts/achriom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/achriom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/achriom-com/vendors/achriom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/achriom-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.achriom.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.achriom.com/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.achriom.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.achriom.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://www.achriom.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.achriom.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/achriom
- group: auth
  href: https://artifacts.apis.io/achriom-com/security/achriom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/achriom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.achriom.com/
- group: commercial
  href: https://artifacts.apis.io/achriom-com/terms/achriom-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/achriom-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/achriom-com/privacy/achriom-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/achriom-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/achriom-com/eligibility/achriom-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/achriom-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/achriom-com/data-license/achriom-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/achriom-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/achriom/achriom-claude-plugin
coverage:
  checked: '2026-10-31'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found on the API host.
  evidence:
  - status: 404
    url: https://api.achriom.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: Achriom provides a unified platform to track books, movies, TV shows, music, anime, games, and podcasts. Users can create personal libraries, discover new content, and see connections between media they love. The service offers detailed metadata, recommendations, and the ability to share collections with friends, aiming to be a one‑stop hub for entertainment enthusiasts.
image: https://api.achriom.com/public/og/default/home.jpg?v=o5o1n4
layout: provider
modified: '2026-10-31'
name: Achriom
nav: Providers
network: true
overview: 'Achriom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Entertainment, Library, Discovery, and Community.


  Achriom''s developer surface includes support, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Achriom Plans Pricing
  plan_count: 2
  slug: achriom-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 22.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/achriom-com/achriom-com-2026-12-08T090911.png
security:
- kind: domain-security
  name: Achriom Domain Security
  slug: achriom-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: achriom-com
tags:
- Media
- Entertainment
- Library
- Discovery
- Community
website: https://www.achriom.com/
---
