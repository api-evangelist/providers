---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    auth_clarity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: IDnow Agentic Access
  operation_count: 5
  slug: idnow-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://gateway.idnow.de/api/v1
  baseurl_source: declared
  description: The Authentication API from IDnow — 1 operation(s) for authentication.
  name: IDnow Authentication API
  slug: idnow-authentication-api
- baseURL: https://gateway.idnow.de/api/v1
  baseurl_source: declared
  description: The Identifications API from IDnow — 2 operation(s) for identifications.
  name: IDnow Identifications API
  slug: idnow-identifications-api
- baseURL: https://gateway.idnow.de/api/v1
  baseurl_source: declared
  description: The Results API from IDnow — 1 operation(s) for results.
  name: IDnow Results API
  slug: idnow-results-api
- baseURL: https://gateway.idnow.de/api/v1
  baseurl_source: declared
  description: The VideoIdent API from IDnow — 1 operation(s) for videoident.
  name: IDnow VideoIdent API
  slug: idnow-videoident-api
artifact_total: 16
collections:
- collection_type: open
  name: IDnow Gateway Authentication API
  slug: open-idnow-authentication-api
- collection_type: open
  name: IDnow Gateway Authentication Identifications API
  slug: open-idnow-identifications-api
- collection_type: open
  name: IDnow Gateway Authentication Results API
  slug: open-idnow-results-api
- collection_type: open
  name: IDnow Gateway Authentication VideoIdent API
  slug: open-idnow-videoident-api
- collection_type: open
  name: IDnow Gateway API
  slug: open-idnow
common:
- group: agent
  href: https://artifacts.apis.io/idnow/agentic-access/idnow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/idnow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/idnow/security/idnow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/idnow-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/idnow/authentication/idnow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/idnow-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/idnow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/idnow
- group: company
  title: ''
  type: Website
  url: https://www.idnow.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.idnow.io/developers/
- group: commercial
  href: https://artifacts.apis.io/idnow/plans/idnow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/idnow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/idnow/rate-limits/idnow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/idnow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/idnow/finops/idnow-finops.yml
  title: ''
  type: FinOps
  url: finops/idnow-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://idnow.io/feed/
created: '2026-06-25'
description: IDnow is a European identity-verification platform offering automated (AutoIdent) and human-assisted (VideoIdent) KYC/identity proofing, plus eID and qualified electronic signing (eSign). Its RESTful gateway API lets companies create identification orders, drive the verification flow, retrieve results and documents, and subscribe to status webhooks.
finops:
- has_sources: true
  method: generated
  name: IDnow Finops
  primary_unit: ''
  service_category: Identity and Compliance
  slug: idnow-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/idnow.png
layout: provider
modified: '2026-06-25'
name: IDnow
nav: Providers
network: true
overview: 'IDnow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Identifications API, Results API, and 1 more. Tagged areas include Identity Verification, KYC, Identity Proofing, AML, and E-Signature.


  The IDnow catalog on APIs.io includes 1 Spectral governance ruleset.


  IDnow''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: IDnow Plans Pricing
  plan_count: 1
  slug: idnow-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: IDnow Rate Limits
  slug: idnow-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: IDnow API Rules
  rule_count: 55
  severity_counts:
    error: 52
    hint: 0
    info: 2
    warn: 1
  slug: idnow-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.0
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/idnow/idnow-2026-07-25T222031.png
security:
- kind: authentication
  name: IDnow Authentication
  slug: idnow-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: IDnow Domain Security
  slug: idnow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: idnow
tags:
- Identity Verification
- KYC
- Identity Proofing
- AML
- E-Signature
website: https://www.idnow.io
---
