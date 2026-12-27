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
- description: API documentation for Gallery Systems collection management platform, as described in the Guides section.
  name: Gallery Systems API
  slug: gallery-systems-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.gallerysystems.com/security-compliance-at-gallery-systems/
- group: agent
  href: https://artifacts.apis.io/gallery-systems/llms/gallery-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gallery-systems-llms.txt
- group: agent
  href: https://artifacts.apis.io/gallery-systems/well-known/gallery-systems-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gallery-systems-well-known.yml
- group: other
  href: https://artifacts.apis.io/gallery-systems/hosts/gallery-systems-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gallery-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/gallery-systems/vendors/gallery-systems-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gallery-systems-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gallery-systems/security/gallery-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gallery-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gallery-systems/security/gallery-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gallery-systems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gallerysystems.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gallerysystems.com/resources/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.gallerysystems.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://www.gallerysystems.com/client-support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gallerysystems.com/privacy-policy/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are HTML without machine‑readable OpenAPI or other specs.
  evidence:
  - status: 200
    url: https://www.gallerysystems.com/category/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Gallery Systems provides comprehensive collection management software for museums, galleries, and private collections. Their TMS suite offers digital asset management, cataloging, conservation documentation, and exhibition planning tools, serving institutions like the Getty and MoMA. The platform emphasizes security, scalability, and integration with existing workflows, supporting both cloud and on-premises deployments.
image: https://www.gallerysystems.com/wp-content/uploads/2026/11/Screenshot-2026-11-03-111755.png
layout: provider
modified: '2026-11-16'
name: Gallery Systems (TMS)
nav: Providers
network: true
overview: 'Gallery Systems (TMS) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collection, Museum Software, Digital Asset Management, and Cloud.


  Gallery Systems (TMS)''s developer surface includes documentation, support, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.67
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gallery-systems/gallery-systems-2026-12-08T211319.png
security:
- kind: domain-security
  name: Gallery Systems (TMS) Domain Security
  slug: gallery-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gallery Systems (TMS) Trust Center
  slug: gallery-systems-trust-center
  summary_line: ISO 27001, FedRAMP, GDPR
slug: gallery-systems
tags:
- Company
- Collection
- Museum Software
- Digital Asset Management
- Cloud
website: https://www.gallerysystems.com/
---
