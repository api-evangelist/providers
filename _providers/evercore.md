---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Evercore Inc API provides access to platform services and data for enterprise integration and automation.
  name: Evercore Inc API
  slug: evercore-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/evercore/hosts/evercore-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evercore-hosts.yml
- group: other
  href: https://artifacts.apis.io/evercore/vendors/evercore-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evercore-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evercore.com/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://support.evercore.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.evercore.com/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.evercore.com/who-we-are/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://help.evercore.com/
- group: commercial
  href: https://artifacts.apis.io/evercore/plans/evercore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evercore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evercore/rate-limits/evercore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evercore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evercore/finops/evercore-finops.yml
  title: ''
  type: FinOps
  url: finops/evercore-finops.yml
- group: auth
  href: https://artifacts.apis.io/evercore/security/evercore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evercore-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evercore-inc
- group: company
  title: ''
  type: Website
  url: https://www.evercore.com
- group: company
  title: ''
  type: Blog
  url: https://www.evercore.com/media/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after exhaustive probing.
  evidence:
  - status: none
    url: https://api.evercore.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-04-19'
description: Evercore Inc is a major US corporation and Fortune 1000 company. The Evercore Inc API provides programmatic access to its platform services, data, and integrations for enterprise customers and partners.
finops:
- has_sources: true
  method: generated
  name: Evercore Finops
  primary_unit: ''
  service_category: Investment Banking / Advisory
  slug: evercore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evercore.png
layout: provider
modified: '2026-04-19'
name: Evercore
nav: Providers
network: true
overview: 'Evercore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Investment Banking, Advisory, Wealth Management, Mergers and Acquisitions, and Corporate Finance.


  Evercore''s developer surface includes support, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Evercore Plans Pricing
  plan_count: 1
  slug: evercore-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Evercore Rate Limits
  slug: evercore-rate-limits
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 20.4
      score: 4.8
      weight: 0.15
    base: 13.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.06
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evercore/evercore-2026-06-20T180905.png
security:
- kind: domain-security
  name: Evercore Domain Security
  slug: evercore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evercore
tags:
- Investment Banking
- Advisory
- Wealth Management
- Mergers and Acquisitions
- Corporate Finance
website: https://www.evercore.com
---
