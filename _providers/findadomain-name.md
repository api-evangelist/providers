---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
- description: JSON-RPC MCP endpoint providing domain name generation tools.
  name: MCP
  slug: mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/findadomain-name/plans/findadomain-name-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/findadomain-name-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/findadomain-name/llms/findadomain-name-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findadomain-name-llms.txt
- group: other
  href: https://artifacts.apis.io/findadomain-name/hosts/findadomain-name-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findadomain-name-hosts.yml
- group: other
  href: https://artifacts.apis.io/findadomain-name/vendors/findadomain-name-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findadomain-name-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://findadomain.name/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://findadomain.name/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://findadomain.name/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://findadomain.name/extensions/news
- group: other
  title: ''
  type: Leadership
  url: https://findadomain.name/extensions/team
- group: company
  title: ''
  type: Blog
  url: https://findadomain.name/blog
- group: auth
  href: https://artifacts.apis.io/findadomain-name/security/findadomain-name-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findadomain-name-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findadomain.name/
created: '2026-11-08'
description: Findadomain.name offers a free domain name generator and availability checker. Users can generate domain ideas, check their availability, and compare registration and renewal quotes without creating an account. The service provides instant results and pricing information, aiming to simplify the domain selection process for individuals and businesses.
image: https://findadomain.name/opengraph-image
layout: provider
modified: '2026-11-08'
name: Findadomain.name
nav: Providers
network: true
overview: 'Findadomain.name is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Domain, Generator, Availability, and Free.


  Findadomain.name''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Findadomain.name Plans Pricing
  plan_count: 1
  slug: findadomain-name-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 76.8
    operational_transparency: 0.0
  previous_composite: 15.7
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
  name: Findadomain.name Domain Security
  slug: findadomain-name-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: findadomain-name
tags:
- Company
- Domain
- Generator
- Availability
- Free
website: https://findadomain.name/
---
