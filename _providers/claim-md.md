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
    auth_clarity: bearer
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
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Claim.MD Agentic Access
  operation_count: 15
  slug: claim-md-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- baseURL: https://svc.claim.md/services
  baseurl_source: declared
  description: Claim status responses, modifications, and notes.
  name: Claim.MD Claim Status API
  slug: claim-md-claim-status-api
- baseURL: https://svc.claim.md/services
  baseurl_source: declared
  description: Claim file upload and reconciliation.
  name: Claim.MD Claims API
  slug: claim-md-claims-api
- baseURL: https://svc.claim.md/services
  baseurl_source: declared
  description: Real-time eligibility and benefit verification (270/271).
  name: Claim.MD Eligibility API
  slug: claim-md-eligibility-api
- baseURL: https://svc.claim.md/services
  baseurl_source: declared
  description: Electronic remittance advice (835) listing and retrieval.
  name: Claim.MD ERA API
  slug: claim-md-era-api
- baseURL: https://svc.claim.md/services
  baseurl_source: declared
  description: Payer directory, enrollment, appeals, and webhooks.
  name: Claim.MD Reference API
  slug: claim-md-reference-api
artifact_total: 18
collections:
- collection_type: open
  name: Claim.MD Claim Status API
  slug: open-claim-md-claim-status-api
- collection_type: open
  name: Claim.MD Claim Status Claims API
  slug: open-claim-md-claims-api
- collection_type: open
  name: Claim.MD Claim Status Eligibility API
  slug: open-claim-md-eligibility-api
- collection_type: open
  name: Claim.MD Claim Status ERA API
  slug: open-claim-md-era-api
- collection_type: open
  name: Claim.MD Claim Status Reference API
  slug: open-claim-md-reference-api
- collection_type: open
  name: Claim.MD API
  slug: open-claim-md
common:
- group: other
  href: https://artifacts.apis.io/claim-md/capabilities/claim-md-capability-edges.yml
  title: Claim.MD Business Capability Map
  type: CapabilityMap
  url: capabilities/claim-md-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/claim-md/agentic-access/claim-md-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/claim-md-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/claim-md/security/claim-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/claim-md-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/claim-md/authentication/claim-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/claim-md-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/claim.md
- group: company
  title: ''
  type: Website
  url: https://www.claim.md
- group: docs
  title: ''
  type: Documentation
  url: https://docs.claim.md/docs/index
- group: commercial
  href: https://artifacts.apis.io/claim-md/plans/claim-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/claim-md-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/claim-md/rate-limits/claim-md-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/claim-md-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/claim-md/finops/claim-md-finops.yml
  title: ''
  type: FinOps
  url: finops/claim-md-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.claim.md/news
created: '2026-06-21'
description: Claim.MD is a medical-claims clearinghouse that connects healthcare providers and software vendors to thousands of payers. Its REST API (authenticated with an AccountKey) supports electronic claim submission (837P/837I), claim status tracking, electronic remittance advice (835 ERA), real-time eligibility (270/271), and file upload/download workflows.
finops:
- has_sources: true
  method: generated
  name: Claim.MD Finops
  primary_unit: ''
  service_category: Healthcare Clearinghouse
  slug: claim-md-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/claim-md.png
layout: provider
modified: '2026-06-21'
name: Claim.MD
nav: Providers
network: true
overview: 'Claim.MD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Claim Status API, Claims API, Eligibility API, and 2 more. Tagged areas include Healthcare, Medical Claims, Clearinghouse, EDI, and X12.


  The Claim.MD catalog on APIs.io includes 1 Spectral governance ruleset.


  Claim.MD''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Claim.MD Plans Pricing
  plan_count: 2
  slug: claim-md-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Claim.MD Rate Limits
  slug: claim-md-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Claim.MD API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: claim-md-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 16.6
      score: 8.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 50.0
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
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
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/claim-md/claim-md-2026-07-25T205451.png
security:
- kind: authentication
  name: Claim.MD Authentication
  slug: claim-md-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Claim.MD Domain Security
  slug: claim-md-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: claim-md
tags:
- Healthcare
- Medical Claims
- Clearinghouse
- EDI
- X12
- Revenue Cycle
- Health Insurance
website: https://www.claim.md
---
