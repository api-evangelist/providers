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
- description: Provides structured advocacy data integration for organizations.
  name: Advocacy API
  slug: advocacy-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/votervoice/hosts/votervoice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/votervoice-hosts.yml
- group: other
  href: https://artifacts.apis.io/votervoice/vendors/votervoice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/votervoice-vendors.yml
- group: auth
  href: https://artifacts.apis.io/votervoice/security/votervoice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/votervoice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://votervoice.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://info.votervoice.net/
- group: docs
  title: ''
  type: Documentation
  url: https://info.votervoice.net/advocacy-api
- group: docs
  title: ''
  type: APIReference
  url: https://info.votervoice.net/advocacy-api
- group: commercial
  title: ''
  type: Pricing
  url: https://info.votervoice.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://fiscalnote.com/blog/policynote-grassroots-data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fiscalnote.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fiscalnote.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://info.votervoice.net/contact
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/fiscalnote/workspace/votervoice
coverage:
  checked: '2026-11-16'
  detail: The provider's docs page does not expose a machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec.
  evidence:
  - status: 404
    url: https://info.votervoice.net/openapi.json
  - status: 404
    url: https://info.votervoice.net/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Votervoice provides grassroots and grasstops digital advocacy software, enabling organizations to mobilize supporters, connect directly with lawmakers, and integrate advocacy data into core systems. As part of FiscalNote, Votervoice offers an API for advocacy data, campaign management, and targeted advertising, serving nonprofits, corporations, and associations worldwide.
image: https://info.votervoice.net/wp-content/uploads/2025/05/Meta-VV-web-05-08-25-1.png
layout: provider
modified: '2026-11-16'
name: Votervoice
nav: Providers
network: true
overview: 'Votervoice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advocacy, Grassroots, Digital Advocacy, Advertising Services, and Election Hub.


  Votervoice''s developer surface includes documentation, API reference, pricing, engineering blog, support, and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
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
  name: Votervoice Domain Security
  slug: votervoice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: votervoice
tags:
- Advocacy
- Grassroots
- Digital Advocacy
- Advertising Services
- Election Hub
- ROI Reporting
website: https://votervoice.net/
---
