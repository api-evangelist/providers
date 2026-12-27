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
    consent_identity: signal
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
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Evident Agentic Access
  operation_count: 3
  slug: evident-id-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://verify.api.evidentid.com/api/v1
  baseurl_source: declared
  description: The Results API from Evident — 1 operation(s) for results.
  name: Evident Results API
  slug: evident-id-results-api
- baseURL: https://verify.api.evidentid.com/api/v1
  baseurl_source: declared
  description: The Submission API from Evident — 1 operation(s) for submission.
  name: Evident Submission API
  slug: evident-id-submission-api
- baseURL: https://verify.api.evidentid.com/api/v1
  baseurl_source: declared
  description: The Verification Requests API from Evident — 2 operation(s) for verification requests.
  name: Evident Verification Requests API
  slug: evident-id-verification-requests-api
artifact_total: 14
collections:
- collection_type: open
  name: Evident VerifyAPI and Submit Results API
  slug: open-evident-id-results-api
- collection_type: open
  name: Evident VerifyAPI and Submit Results Submission API
  slug: open-evident-id-submission-api
- collection_type: open
  name: Evident VerifyAPI and Submit Results Verification Requests API
  slug: open-evident-id-verification-requests-api
- collection_type: open
  name: Evident VerifyAPI and SubmitAPI
  slug: open-evident-id
common:
- group: other
  href: https://artifacts.apis.io/evident-id/capabilities/evident-id-capability-edges.yml
  title: Evident Business Capability Map
  type: CapabilityMap
  url: capabilities/evident-id-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/evident-id/agentic-access/evident-id-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evident-id-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/evident-id/security/evident-id-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evident-id-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/evident-id/authentication/evident-id-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evident-id-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evidentid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evident-id
- group: company
  title: ''
  type: Website
  url: https://www.evidentid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.evidentid.com/v1
- group: commercial
  href: https://artifacts.apis.io/evident-id/plans/evident-id-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evident-id-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/evident-id/rate-limits/evident-id-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evident-id-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evident-id/finops/evident-id-finops.yml
  title: ''
  type: FinOps
  url: finops/evident-id-finops.yml
created: '2026-06-25'
description: Evident (Evident ID) is an identity and credential verification platform that lets businesses verify identity, background, certifications, licenses, and insurance (Certificate of Insurance / COI) on third parties through a single REST API. Its VerifyAPI and SubmitAPI orchestrate verification requests across thousands of attributes and authoritative data sources, returning fact-checked results with webhook notifications.
finops:
- has_sources: true
  method: generated
  name: Evident Finops
  primary_unit: ''
  service_category: Identity and Verification
  slug: evident-id-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evident-id.png
layout: provider
modified: '2026-06-25'
name: Evident
nav: Providers
network: true
overview: 'Evident publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Results API, Submission API, and Verification Requests API. Tagged areas include Identity Verification, Credential Verification, Background Checks, Insurance Verification, and COI.


  The Evident catalog on APIs.io includes 1 Spectral governance ruleset.


  Evident''s developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Evident Plans Pricing
  plan_count: 4
  slug: evident-id-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 3
  name: Evident Rate Limits
  slug: evident-id-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Evident API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: evident-id-rules
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.21
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 28.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/evident-id/evident-id-2026-07-25T213758.png
security:
- kind: authentication
  name: Evident Authentication
  slug: evident-id-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Evident Domain Security
  slug: evident-id-domain-security
  summary_line: TLSv1.3 · DMARC
slug: evident-id
tags:
- Identity Verification
- Credential Verification
- Background Checks
- Insurance Verification
- COI
website: https://www.evidentid.com
---
