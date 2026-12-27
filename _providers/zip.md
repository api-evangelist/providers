---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Zip Procurement API is a REST-based interface for automating and integrating enterprise procurement workflows. It provides endpoints for managing intake requests, vendor onboarding, approval routi
  name: Zip Procurement API
  slug: zip-procurement-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/zip/json-ld/zip-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zip-context.jsonld
- group: auth
  title: ''
  type: Compliance
  url: https://zip.com/trust
- group: agent
  href: https://artifacts.apis.io/zip/llms/zip-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zip-llms.txt
- group: auth
  href: https://artifacts.apis.io/zip/well-known/zip-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zip-app-security.txt
- group: auth
  href: https://artifacts.apis.io/zip/well-known/zip-api-ziphq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zip-api-ziphq-com-security.txt
- group: auth
  href: https://artifacts.apis.io/zip/well-known/zip-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zip-api-security.txt
- group: agent
  href: https://artifacts.apis.io/zip/well-known/zip-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zip-well-known.yml
- group: other
  href: https://artifacts.apis.io/zip/hosts/zip-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zip-hosts.yml
- group: build
  href: https://artifacts.apis.io/zip/integrations/zip-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zip-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zip/vendors/zip-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zip-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zip.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zip.com/trust/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://zip.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://app.zip.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://zip.com/products/supplier-onboarding
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.ziphq.com/
- group: auth
  href: https://artifacts.apis.io/zip/security/zip-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zip-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zip/security/zip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zip-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zip.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ziphq.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ziphq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theziphq/
- group: company
  title: ''
  type: Blog
  url: https://zip.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zip.com/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zip.com
- group: other
  title: ''
  type: X
  url: https://x.com/theziphq
- group: commercial
  href: https://artifacts.apis.io/zip/plans/zip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zip/rate-limits/zip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zip/finops/zip-finops.yml
  title: ''
  type: FinOps
  url: finops/zip-finops.yml
- group: company
  href: https://artifacts.apis.io/zip/blogs/blogs.json
  title: ''
  type: BlogPosts
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/zip/json-ld/zip-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/zip-context.jsonld
- group: other
  href: https://artifacts.apis.io/zip/compliance/zip-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zip-compliance.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://developers.ziphq.com/mcp
  - status: 401
    url: https://api.ziphq.com/graphql
  - status: 401
    url: https://api.ziphq.com/mcp
  - status: 401
    url: https://api.zip.com/graphql
  - status: 401
    url: https://api.zip.com/mcp
  - status: 200
    url: https://zip.com
  reason: partner-login
  state: gated
created: '2026-06-13'
description: Zip is an AI-powered procurement orchestration platform that provides a REST API for managing the full intake-to-pay lifecycle. The API enables developers to build custom integrations that extract, create, and update procurement data including intake requests, vendor onboarding, approval workflows, and contract management. Authentication is handled via API keys passed as Basic Auth credentials, with separate sandbox and production environments available. Zip's platform serves enterprise customers by creating a single front door for all corporate purchase requests and routing them through configurable approval chains before connecting to ERPs and financial systems. The API supports webhook callbacks for async event notifications when procurement workflows complete, enabling deep integration with existing enterprise toolchains.
finops:
- has_sources: false
  method: generated
  name: Zip Finops
  primary_unit: ''
  service_category: ''
  slug: zip-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zip.png
jsonld:
- class_count: 11
  name: Zip Context
  property_count: 26
  slug: zip-context
layout: provider
modified: '2026-06-13'
name: Zip
nav: Providers
network: true
overview: 'Zip is listed with 1 API on the [APIs.io](https://apis.io/) network: Procurement API. Tagged areas include Procurement, Spend Management, Intake to Pay, Approval Workflows, and Vendor Management.


  The Zip catalog on APIs.io includes 1 JSON-LD context.


  Zip''s developer surface includes getting-started guide, documentation, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: Zip Plans Pricing
  plan_count: 1
  slug: zip-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Zip Rate Limits
  slug: zip-rate-limits
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 40.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.93
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 46.0
    developer_ergonomics: 32.6
    discoverability: 85.7
    operational_transparency: 33.3
  previous_composite: 42.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zip/zip-2026-06-20T201914.png
security:
- kind: domain-security
  name: Zip Domain Security
  slug: zip-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zip Trust Center
  slug: zip-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: zip
tags:
- Procurement
- Spend Management
- Intake to Pay
- Approval Workflows
- Vendor Management
- Contract Management
- Enterprise Software
- Fintech
website: https://zip.com
---
