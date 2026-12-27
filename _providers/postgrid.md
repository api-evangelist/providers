---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: A REST API for programmatically sending letters, postcards, checks, and self-mailers. Handles printing, postage, and delivery with support for templates, contacts, tracking, webhooks, and both test an
  name: PostGrid Print & Mail API
  slug: print-mail-api
- description: A REST API for real-time address autocomplete, verification, and standardization for US and Canadian addresses. Supports CASS-certified validation, geocoding (latitude/longitude), freeform address par
  name: PostGrid US & Canada Address Verification API
  slug: address-verification-api
- description: A REST API for verifying, standardizing, and autocompleting addresses across 245+ countries worldwide. Supports real-time lookups and bulk verification workflows. Authenticated via x-api-key header.
  name: PostGrid International Address Verification API
  slug: international-address-verification-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/postgrid/security/postgrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postgrid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.postgrid.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.postgrid.com/
- group: other
  title: ''
  type: Developers
  url: https://www.postgrid.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/postgrid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/postgrid
- group: other
  title: ''
  type: X
  url: https://x.com/postgridinc
- group: company
  title: ''
  type: Blog
  url: https://www.postgrid.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.postgrid.com/updates-and-releases/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postgrid.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.postgrid.com/
- group: operate
  title: ''
  type: Support
  url: https://www.postgrid.com/help-support/
- group: commercial
  href: https://artifacts.apis.io/postgrid/plans/postgrid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postgrid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/postgrid/rate-limits/postgrid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/postgrid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/postgrid/finops/postgrid-finops.yml
  title: ''
  type: FinOps
  url: finops/postgrid-finops.yml
created: '2026-06-12'
description: PostGrid is a physical mail automation platform that provides REST APIs for sending printed letters, postcards, checks, and self-mailers at scale. It offers a Print & Mail API that enables developers to programmatically trigger and manage direct mail campaigns with full personalization and tracking support. PostGrid also provides US & Canada Address Verification and International Address Verification APIs covering 245+ countries for real-time autocomplete, standardization, geocoding, and bulk batch verification. The platform supports both test and live API environments, integrates natively with Salesforce, HubSpot, Zapier, and Marketo, and handles postage, printing, and delivery end-to-end.
finops:
- has_sources: false
  method: generated
  name: PostGrid Finops
  primary_unit: ''
  service_category: ''
  slug: postgrid-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/postgrid.png
jsonld:
- class_count: 8
  name: Postgrid Context
  property_count: 0
  slug: postgrid-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.postgrid.com over HTTP.
  name: PostGrid MCP Server
  slug: postgrid
modified: '2026-06-12'
name: PostGrid
nav: Providers
network: true
overview: 'PostGrid is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Print & Mail API, and 2 more. Tagged areas include Direct Mail, Print & Mail, Address Verification, Address Validation, and Postcards.


  The PostGrid catalog on APIs.io includes 1 JSON-LD context.


  PostGrid''s developer surface includes documentation, engineering blog, changelog, pricing, support, and 10 more developer resources.'
plans:
- name: PostGrid Plans Pricing
  plan_count: 13
  slug: postgrid-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: PostGrid Rate Limits
  slug: postgrid-rate-limits
score:
  band: thin
  composite: 27.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 28.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 49.0
    developer_ergonomics: 12.8
    discoverability: 73.3
    operational_transparency: 31.0
  previous_composite: 27.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/postgrid/postgrid-2026-06-20T191958.png
security:
- kind: domain-security
  name: PostGrid Domain Security
  slug: postgrid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postgrid
tags:
- Direct Mail
- Print & Mail
- Address Verification
- Address Validation
- Postcards
- Letters
- Checks
- Physical Mail
- Mail Automation
- Address Autocomplete
- Geocoding
website: https://www.postgrid.com/
---
