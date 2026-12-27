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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/brightree/security/brightree-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightree-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightree.com
- group: build
  title: ''
  type: Integrations
  url: https://www.brightree.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://www.brightree.com/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.brightree.com/professional-services-customer-support/
- group: start
  title: ''
  type: Login
  url: https://www.brightree.com/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resmed.com/en-us/privacy/?ref=brightree
created: '2026-07-17'
description: Brightree is a ResMed company providing cloud-based business management software for post-acute care providers, including home medical equipment (HME), durable medical equipment (DME), home infusion and specialty pharmacy, orthotics and prosthetics, and home health and hospice organizations. Its platform automates the end-to-end operational workflow from intake, documentation and inventory through billing, delivery, resupply, and patient engagement. Brightree does not publish a public, self-service developer API; integrations are delivered through a partner-gated Integrated Vendor program, so this profile is limited to the company's public web presence rather than a developer portal or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightree.png
layout: provider
modified: '2026-07-18'
name: Brightree
nav: Providers
network: true
overview: 'Brightree is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Home Medical Equipment, DME, and HME.


  Brightree''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 10.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/brightree/brightree-2026-07-25T203852.png
security:
- kind: domain-security
  name: Brightree Domain Security
  slug: brightree-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: brightree
tags:
- Company
- Healthcare
- Home Medical Equipment
- DME
- HME
- Pharmacy
- Post-Acute Care
- Health IT
- ResMed
website: https://www.brightree.com
---
