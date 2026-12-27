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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/lukija-app/plans/lukija-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lukija-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lukija-app/llms/lukija-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lukija-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/lukija-app/well-known/lukija-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lukija-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/lukija-app/hosts/lukija-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lukija-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/lukija-app/vendors/lukija-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lukija-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/lukija-app/security/lukija-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lukija-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lukija.app/
- group: company
  title: ''
  type: Blog
  url: https://lukija.app/blog
- group: operate
  title: ''
  type: Support
  url: https://lukija.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lukija.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lukija.app/privacy
coverage:
  checked: '2026-11-17'
  detail: Provider documentation lists pricing but no public OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://lukija.app/#pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Lukija is a Finnish language learning platform that helps users learn Finnish by reading content they love, such as classic books, news articles, and YouTube videos. The service extracts text, provides translations, grammar explanations, and interactive quizzes, allowing learners to build vocabulary and comprehension in context. It offers a subscription model with pricing options and integrates a Chrome extension for seamless reading on the web.
image: https://lukija.app/opengraph-image.png?opengraph-image.36gb0k_bkgg2o.png
layout: provider
modified: '2026-11-17'
name: Lukija
nav: Providers
network: true
overview: 'Lukija is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Language Learning, Education, Finnish, Software-as-a-Service, and Reading.


  Lukija''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: Lukija Plans Pricing
  plan_count: 3
  slug: lukija-app-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lukija-app/lukija-app-2026-12-08T225520.png
security:
- kind: domain-security
  name: Lukija Domain Security
  slug: lukija-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lukija-app
tags:
- Language Learning
- Education
- Finnish
- Software-as-a-Service
- Reading
website: https://lukija.app/
---
