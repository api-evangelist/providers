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
api_count: 2
apis:
- description: Validate email addresses, phone numbers, VAT numbers and domain names
  name: Cloudmersive Validate
  slug: cloudmersive-validate
- description: Validate international phone numbers
  name: Cloudmersive Validate
  slug: cloudmersive-validate
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/cloudmersive-validate/security/cloudmersive-validate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudmersive-validate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cloudmersive.com/validate-api
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Website
  url: https://cloudmersive.com/phone-number-validation-API
created: '2026-05-28'
description: Validate email addresses, phone numbers, VAT numbers and domain names
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cloudmersive-validate.png
layout: provider
modified: '2026-05-28'
name: Cloudmersive Validate
nav: Providers
network: true
overview: Cloudmersive Validate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Email and Public APIs.
random_paper: 25
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 3
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudmersive-validate/cloudmersive-validate-2026-06-20T174616.png
security:
- kind: domain-security
  name: Cloudmersive Validate Domain Security
  slug: cloudmersive-validate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudmersive-validate
tags:
- Email
- Public APIs
website: https://cloudmersive.com/validate-api
---
