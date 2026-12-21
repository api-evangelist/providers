---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.1
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nubela Agentic Access
  operation_count: 11
  slug: nubela-agentic-access
  summary_line: 11 operations
api_count: 4
apis:
- baseURL: https://nubela.co/proxycurl/api/
  baseurl_source: declared
  description: The Company API from Nubela — 6 operation(s) for company.
  name: Nubela Company API
  slug: nubela-company-api
- baseURL: https://nubela.co/proxycurl/api/
  baseurl_source: declared
  description: The Competitor API from Nubela — 1 operation(s) for competitor.
  name: Nubela Competitor API
  slug: nubela-competitor-api
- baseURL: https://nubela.co/proxycurl/api/
  baseurl_source: declared
  description: The Customer API from Nubela — 1 operation(s) for customer.
  name: Nubela Customer API
  slug: nubela-customer-api
- baseURL: https://nubela.co/proxycurl/api/
  baseurl_source: declared
  description: The Employee API from Nubela — 3 operation(s) for employee.
  name: Nubela Employee API
  slug: nubela-employee-api
artifact_total: 16
collections:
- collection_type: open
  name: Nubela Proxycurl Company API
  slug: open-nubela-company-api
- collection_type: open
  name: Nubela Proxycurl Company Competitor API
  slug: open-nubela-competitor-api
- collection_type: open
  name: Nubela Proxycurl Company Customer API
  slug: open-nubela-customer-api
- collection_type: open
  name: Nubela Proxycurl Company Employee API
  slug: open-nubela-employee-api
- collection_type: open
  name: Nubela Proxycurl API
  slug: open-nubela
common:
- group: commercial
  href: https://artifacts.apis.io/nubela/plans/nubela-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nubela-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nubela/rate-limits/nubela-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nubela-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nubela/finops/nubela-finops.yml
  title: ''
  type: FinOps
  url: finops/nubela-finops.yml
- group: other
  href: https://artifacts.apis.io/nubela/capabilities/nubela-capability-edges.yml
  title: Nubela Business Capability Map
  type: CapabilityMap
  url: capabilities/nubela-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nubela/agentic-access/nubela-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nubela-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nubela/security/nubela-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nubela-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nubela/authentication/nubela-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nubela-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nubela
- group: company
  title: ''
  type: Website
  url: https://nubela.co/proxycurl/
- group: docs
  title: ''
  type: Documentation
  url: https://nubela.co/proxycurl/docs
- group: agent
  title: ''
  type: LlmsText
  url: https://nubela.co/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://nubela.co/blog/feed
created: '2025-02-08'
description: Build and scale data-driven applications on people and companies with Nubela's Proxycurl API without worrying about scaling a web scraping and data-science team.
finops:
- has_sources: false
  method: generated
  name: Nubela Finops
  primary_unit: request
  service_category: API
  slug: nubela-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nubela.png
layout: provider
modified: '2026-05-19'
name: Nubela
nav: Providers
network: true
overview: 'Nubela is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Company API, Competitor API, Customer API, and 1 more. Tagged areas include Companies, Data, People, and Web Scraping.


  The Nubela catalog on APIs.io includes 1 Spectral governance ruleset.


  Nubela''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Nubela Plans Pricing
  plan_count: 3
  slug: nubela-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: Nubela Rate Limits
  slug: nubela-rate-limits
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Nubela API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: nubela-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 28.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 23.3
    discoverability: 60.7
    operational_transparency: 11.9
  previous_composite: 26.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nubela/nubela-2026-06-20T190506.png
security:
- kind: authentication
  name: Nubela Authentication
  slug: nubela-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Nubela Domain Security
  slug: nubela-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nubela
tags:
- Companies
- Data
- People
- Web Scraping
website: https://nubela.co/proxycurl/
---
