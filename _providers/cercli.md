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
api_count: 1
apis:
- description: Cercli provides an AI-powered recruitment platform. API details are described on the pricing page.
  name: Cercli API
  slug: cercli-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/cercli/hosts/cercli-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cercli-hosts.yml
- group: other
  href: https://artifacts.apis.io/cercli/vendors/cercli-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cercli-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cercli.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.cercli.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cercli
- group: auth
  href: https://artifacts.apis.io/cercli/security/cercli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cercli-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cercli.com
- group: company
  title: ''
  type: Blog
  url: https://www.cercli.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cercli.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cercli.com/terms-and-conditions/
coverage:
  checked: '2026-12-14'
  detail: Pricing page describes API but provides no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://www.cercli.com/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Cercli is an AI-native people platform for HR and recruitment, offering tools to hire faster, manage teams in one place, and automate busywork with AI agents. The service provides candidate sourcing, interview scheduling, employee onboarding, performance management, and analytics, aiming to streamline the entire employee lifecycle for modern organizations.
image: https://www.cercli.com/assets/images/Opengraph.png
layout: provider
modified: '2026-12-13'
name: Cercli
nav: Providers
network: true
overview: 'Cercli is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Human Resources, Recruiting, and People Platform.


  Cercli''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 18.8
      score: 8.2
      weight: 0.15
    base: 14.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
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
  name: Cercli Domain Security
  slug: cercli-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cercli
tags:
- Company
- Artificial Intelligence
- Human Resources
- Recruiting
- People Platform
website: https://www.cercli.com
---
