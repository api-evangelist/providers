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
- description: API for SafeResize tools as documented
  name: SafeResize API
  slug: saferesize-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/saferesize-com/llms/saferesize-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saferesize-com-llms.txt
- group: other
  href: https://artifacts.apis.io/saferesize-com/hosts/saferesize-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saferesize-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/saferesize-com/vendors/saferesize-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saferesize-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://saferesize.com/guides
- group: auth
  href: https://artifacts.apis.io/saferesize-com/security/saferesize-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saferesize-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://saferesize.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://saferesize.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://saferesize.com/terms
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.saferesize.com/openapi.json
  - status: 404
    url: https://api.saferesize.com/openapi.yaml
  - status: 404
    url: https://api.saferesize.com/swagger.json
  - status: 404
    url: https://api.saferesize.com/v1/openapi.json
  - status: 404
    url: https://api.saferesize.com/api-docs
  - status: 404
    url: https://api.saferesize.com/docs
  - status: 404
    url: https://api.saferesize.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: SafeResize provides free online tools to resize passport and visa photos, compress PDFs, and adjust image file sizes to meet official specifications. Users can select country-specific photo requirements, upload images, and obtain files that comply with size, dimension, and format rules without their data leaving the device. The service also offers background removal, upscaling, logo addition, and document scanning features, catering to travelers and professionals needing compliant photo and document files.
image: https://saferesize.com/assets/og-image.png
layout: provider
modified: '2026-11-23'
name: SafeResize
nav: Providers
network: true
overview: 'SafeResize is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Photos, PDF, Image Processing, and Travel.


  SafeResize''s developer surface includes documentation and 7 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SafeResize Domain Security
  slug: saferesize-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saferesize-com
tags:
- Photos
- PDF
- Image Processing
- Travel
website: https://saferesize.com/
---
