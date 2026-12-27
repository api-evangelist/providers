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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: funeralOne Agentic Access
  operation_count: 3
  slug: funeralone-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.funeralone.com
  baseurl_source: declared
  description: Create, update, and retrieve funeral cases (obituaries) for an account.
  name: funeralOne Cases API
  slug: funeralone-cases-api
artifact_total: 9
collections:
- collection_type: open
  name: funeralOne Cases API
  slug: open-funeralone-cases-api
common:
- group: agent
  href: https://artifacts.apis.io/funeralone/agentic-access/funeralone-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/funeralone-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/funeralone/security/funeralone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/funeralone-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/funeralone/authentication/funeralone-authentication.yml
  title: ''
  type: Authentication
  url: authentication/funeralone-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.funeralone.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/funeralone
- group: docs
  title: ''
  type: Documentation
  url: https://api.funeralone.com/docs/
- group: operate
  title: ''
  type: Support
  url: https://support.funeralone.com
- group: commercial
  href: https://artifacts.apis.io/funeralone/plans/funeralone-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/funeralone-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/funeralone/rate-limits/funeralone-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/funeralone-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/funeralone/finops/funeralone-finops.yml
  title: ''
  type: FinOps
  url: finops/funeralone-finops.yml
created: '2026-07-03'
description: funeralOne is a funeral-home technology company whose f1Connect platform delivers funeral-home websites, memorial/tribute pages, Life Tributes tribute videos, memorial webcasting, and e-commerce for independent funeral homes. funeralOne publishes a partner integration API (base https://api.funeralone.com) that lets funeral-management / case-management systems push deceased, obituary, service-event, tribute-video, and family-administration data into a funeral home's f1Connect account so an At-Need case automatically populates the memorial website and Life Tributes. The API is partner-gated - access requires an API key issued by a funeralOne engineer and per-customer AccountExternalId associations - and uses HTTP Basic authentication. Only the Cases resource is publicly documented; the broader website, e-commerce, and webcasting products are delivered through the f1Connect platform rather than a public API.
finops:
- has_sources: true
  method: generated
  name: funeralOne Finops
  primary_unit: ''
  service_category: Web and Application Hosting
  slug: funeralone-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/funeralone.png
layout: provider
modified: '2026-07-03'
name: funeralOne
nav: Providers
network: true
overview: 'funeralOne publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Cases API. Tagged areas include Funeral Homes, Death Care, Obituaries, Tribute Videos, and Memorial Websites.


  The funeralOne catalog on APIs.io includes 1 Spectral governance ruleset.


  funeralOne''s developer surface includes authentication, documentation, support, and 7 more developer resources.'
plans:
- name: funeralOne Plans Pricing
  plan_count: 3
  slug: funeralone-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 2
  name: funeralOne Rate Limits
  slug: funeralone-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: funeralOne API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: funeralone-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 33.7
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/funeralone/funeralone-2026-07-25T215318.png
security:
- kind: authentication
  name: funeralOne Authentication
  slug: funeralone-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: funeralOne Domain Security
  slug: funeralone-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: funeralone
tags:
- Funeral Homes
- Death Care
- Obituaries
- Tribute Videos
- Memorial Websites
- Life Tributes
- Case Management
- Partner API
website: https://www.funeralone.com
---
