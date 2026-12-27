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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/forward-platform/security/forward-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forward-platform-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forwardplatform.com/
- group: company
  title: ''
  type: Blog
  url: https://www.forwardplatform.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forwardplatform.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.forwardplatform.com/contact
- group: other
  href: https://artifacts.apis.io/forward-platform/privacy/forward-platform-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forward-platform-privacy-policy.yml
created: '2026-07-17'
description: FORWARD Platform is a govtech SaaS company (a Techstars portfolio company) offering one secure platform for administering public-benefit programs. It serves governments, nonprofits, and foundations with tooling for program management, online form building, eligibility determination, case management, client communication, referrals, payment disbursement, reporting and analytics, and fraud prevention. FORWARD supports service-delivery programs such as guaranteed basic income, housing assistance, and emergency management, and is packaged in Direct, Pro, Enterprise, and Ally tiers. Enrichment found no public developer API, OpenAPI, SDKs, MCP server, or developer portal — this is a product/marketing web presence only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/forward-platform.png
layout: provider
modified: '2026-07-19'
name: Forward Platform
nav: Providers
network: true
overview: 'Forward Platform is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Government, Non-Profit, and Foundations.


  Forward Platform''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.95
      facet: regulatory
      mean: 13.3
      score: 7.0
      weight: 0.15
    base: 9.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forward-platform/forward-platform-2026-07-25T215029.png
security:
- kind: domain-security
  name: Forward Platform Domain Security
  slug: forward-platform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forward-platform
tags:
- Company
- GovTech
- Government
- Non-Profit
- Foundations
- Program Management
- Case Management
- Payments
- Public Sector
- Service Delivery
website: https://www.forwardplatform.com/
---
