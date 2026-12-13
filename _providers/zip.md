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
  band: agent-aware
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: The Zip Procurement API is a REST-based interface for automating and integrating enterprise procurement workflows. It provides endpoints for managing intake requests, vendor onboarding, approval routi
  name: Zip Procurement API
  slug: zip-procurement-api
artifact_total: 7
common:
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


  Zip''s developer surface includes documentation, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Zip Plans Pricing
  plan_count: 1
  slug: zip-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: Zip Rate Limits
  slug: zip-rate-limits
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 27.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 46.0
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 26.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.35.0
  scored_at: '2026-12-12'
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
  summary_line: TLSv1.3 · DMARC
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
