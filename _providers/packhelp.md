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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Packhelp''s "first-ever API for packaging" — a sales-gated set of web services for building packaging workflows into your own application: sell and quote packaging, access a curated EU-producer catalog'
  name: Packhelp Packaging API
  slug: packhelp-packaging-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/packhelp/security/packhelp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packhelp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packhelp.com/
- group: operate
  title: ''
  type: Support
  url: https://packhelp.com/help/
- group: company
  title: ''
  type: Blog
  url: https://packhelp.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packhelp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://packhelp.com/terms_of_service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://packhelp.com/privacy_policy/
- group: commercial
  href: https://artifacts.apis.io/packhelp/terms/packhelp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/packhelp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/packhelp/privacy/packhelp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/packhelp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/packhelp/eligibility/packhelp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/packhelp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/packhelp/data-license/packhelp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/packhelp-data-license.yml
created: '2026-07-17'
description: Packhelp is a European custom and wholesale packaging platform that lets businesses design, order, and warehouse branded packaging — boxes, mailers, bags, tubes, and accessories — through online design tools and a curated catalog of EU-based producers. Packhelp also markets "the first-ever API for packaging," a sales-gated set of web services that let 3PL, fulfillment, marketplace, logistics, and food-delivery platforms embed packaging quoting, ordering, and a drag-and-drop packaging editor directly into their own applications and whitelabel storefronts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/packhelp.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.packhelp.com over HTTP.
  name: Packhelp MCP Server
  slug: packhelp
modified: '2026-07-20'
name: Packhelp
nav: Providers
network: true
overview: 'Packhelp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Custom Packaging, E-Commerce, and Fulfillment.


  Packhelp''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 4.8
  previous_composite: 13.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/packhelp/packhelp-2026-08-07T191245.png
security:
- kind: domain-security
  name: Packhelp Domain Security
  slug: packhelp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packhelp
tags:
- Company
- Packaging
- Custom Packaging
- E-Commerce
- Fulfillment
- Logistics
- Procurement
- Marketplace
- Sustainability
website: https://packhelp.com/
---
