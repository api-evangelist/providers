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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API endpoint discovered at https://latii.com/api/graphql
  name: Latii API
  slug: latii-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/latii/llms/latii-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latii-llms.txt
- group: agent
  href: https://artifacts.apis.io/latii/well-known/latii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latii-well-known.yml
- group: other
  href: https://artifacts.apis.io/latii/hosts/latii-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latii-hosts.yml
- group: other
  href: https://artifacts.apis.io/latii/vendors/latii-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latii-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://latii.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/latii/security/latii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latii-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latii.com/
- group: docs
  title: ''
  type: Documentation
  url: https://latii.com/pages/our-platform
- group: start
  title: ''
  type: GettingStarted
  url: https://latii.com/pages/request-a-demo
- group: company
  title: ''
  type: About
  url: https://latii.com/pages/about-us-1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://latii.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://latii.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/latii/terms/latii-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latii-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latii/privacy/latii-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latii-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latii/eligibility/latii-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latii-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latii/ai-preferences/latii-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latii-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/latii/data-license/latii-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latii-data-license.yml
created: '2026-10-12'
description: Latii is a SaaS platform that modernizes the window and door industry by providing an AI‑driven marketplace for architects, contractors, and manufacturers. The solution streamlines quoting, ordering, and project lifecycle management, reducing errors and accelerating installations. Latii offers a unified view of product specifications, pricing, and availability, enabling stakeholders to collaborate efficiently from design through installation. Backed by leadout‑capital, the company aims to become the single source of truth for the entire window‑door supply chain.
layout: provider
modified: '2026-10-12'
name: Latii
nav: Providers
network: true
overview: 'Latii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Window-Doors, Marketplace, and Artificial Intelligence.


  Latii''s developer surface includes documentation, getting-started guide, and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 14
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 0.0
  previous_composite: 16.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latii/latii-2026-11-03T134705.png
security:
- kind: domain-security
  name: Latii Domain Security
  slug: latii-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: latii
tags:
- Company
- Software-as-a-Service
- Window-Doors
- Marketplace
- Artificial Intelligence
website: https://latii.com/
---
