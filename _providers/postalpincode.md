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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for getting Pincode details in India
  name: PostalPinCode
  slug: postalpincode
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/postalpincode/hosts/postalpincode-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postalpincode-hosts.yml
- group: operate
  title: ''
  type: Support
  url: http://www.postalpincode.in/Help
- group: auth
  href: https://artifacts.apis.io/postalpincode/security/postalpincode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postalpincode-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: http://www.postalpincode.in/blog/
- group: company
  title: ''
  type: Website
  url: https://www.postalpincode.in/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-22'
  detail: Documentation page provides example API calls but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: http://www.postalpincode.in/Api-Details
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: API for getting Pincode details in India
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postalpincode.png
layout: provider
modified: '2026-10-06'
name: PostalPinCode
nav: Providers
network: true
overview: 'PostalPinCode is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Public APIs, Postal, Postal Codes, India, and Lookup.


  PostalPinCode''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postalpincode/postalpincode-2026-06-20T191949.png
security:
- kind: domain-security
  name: PostalPinCode Domain Security
  slug: postalpincode-domain-security
  summary_line: TLSv1.2
slug: postalpincode
tags:
- Public APIs
- Postal
- Postal Codes
- India
- Lookup
website: https://www.postalpincode.in/
---
