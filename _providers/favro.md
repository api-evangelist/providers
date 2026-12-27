---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public REST API for the Favro planning and collaboration platform: manage organizations, collections, widgets, columns, cards, tasks, tasklists, comments, tags, custom fields, groups, users, and webho'
  name: Favro API
  slug: favro-api
artifact_total: 8
asyncapis:
- description: ''
  name: Favro Webhooks
  slug: favro-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/favro/plans/favro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/favro-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/favro/security/favro-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/favro-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.favro.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://favro.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://favro.com/developer
- group: company
  title: ''
  type: Blog
  url: https://www.favro.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.favro.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://favro.com/signup
- group: operate
  title: ''
  type: Support
  url: https://help.favro.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://help.favro.com/en/articles/1024895-favro-s-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://help.favro.com/en/articles/1019861-favro-s-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.favro.com
- group: auth
  title: ''
  type: Security
  url: https://www.favro.com/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.favro.com/security
- group: auth
  href: https://artifacts.apis.io/favro/security/favro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/favro-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/favro/terms/favro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/favro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/favro/privacy/favro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/favro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/favro/compliance/favro-compliance.yml
  title: ''
  type: Attestations
  url: compliance/favro-compliance.yml
- group: other
  href: https://artifacts.apis.io/favro/eligibility/favro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/favro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/favro/data-license/favro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/favro-data-license.yml
created: '2026-07-17'
description: Favro is a cloud planning and collaboration platform for agile teams, combining planning boards, backlogs, sprint/kanban widgets, roadmaps, and OKR/portfolio management in a single organization-scoped workspace. Its public REST API (https://favro.com/api/v1) exposes organizations, collections, widgets, columns, cards, tasks, tasklists, comments, tags, custom fields, groups, users, and webhooks, authenticated with HTTP Basic auth using an email plus a revocable API token. The API supports request-id cursor pagination, per-plan token-bucket rate limiting with X-RateLimit-* headers, backend-affinity routing via the X-Favro-Backend-Identifier header, outbound webhooks for card and comment events, and SCIM 1.1/2.0 user and group provisioning. Favro is SaaS, backed by Creandum.
finops:
- has_sources: true
  method: derived
  name: Favro Finops
  primary_unit: user
  service_category: ''
  slug: favro-finops
  template: false
image: https://cdn.prod.website-files.com/5eb8d3f3c300199312debf24/6036cf2c15bbbca169cec61a_meta2.png
layout: provider
modified: '2026-07-19'
name: Favro
nav: Providers
network: true
overview: 'Favro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Project Management, Collaboration, and Agile.


  The Favro catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Favro''s developer surface includes documentation, engineering blog, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: Favro Plans Pricing
  plan_count: 3
  slug: favro-plans-pricing
- name: Favro Price Estimates
  plan_count: 0
  slug: favro-price-estimates
random_paper: 22
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 51.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 54.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/favro/favro-2026-07-25T214254.png
security:
- kind: authentication
  name: Favro Authentication
  slug: favro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Favro Domain Security
  slug: favro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Favro Trust Center
  slug: favro-trust-center
  summary_line: ISO 27001, PCI DSS
slug: favro
tags:
- Company
- Software-as-a-Service
- Project Management
- Collaboration
- Agile
- Planning
- Task Management
- Kanban
- Productivity
website: https://www.favro.com/
---
