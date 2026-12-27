---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.shopkeep.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.lightspeedhq.com/shopkeep/ — a different registrable domain (shopkeep.com -> lightspeedhq.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: other
  title: Lightspeed Commerce
  type: ParentCompany
  url: https://apis.io/providers/lightspeed/
- group: auth
  href: https://artifacts.apis.io/shopkeep/security/shopkeep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopkeep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shopkeep.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shopkeep
- group: operate
  title: ''
  type: Support
  url: https://shopkeep-support.lightspeedhq.com/
created: '2026-07-17'
description: ShopKeep was a cloud-based iPad point-of-sale (POS) platform for independent retailers, restaurants, and quick-serve businesses, offering register, inventory, employee management, payments, and analytics. Founded in 2008 and backed by Canaan Partners, ShopKeep was acquired by Lightspeed Commerce in 2020 and its product and brand have since been folded into the Lightspeed Retail (S-Series) line. The marketing domain shopkeep.com now redirects to lightspeedhq.com/shopkeep, and support has migrated to shopkeep-support.lightspeedhq.com. ShopKeep never shipped a publicly documented developer API — a private "API beta" existed circa 2015 and the app backend at api.shopkeep.com remains live as a session-authenticated, undocumented internal service. No public OpenAPI, SDKs, developer portal, or API reference are published, so this profile is identity-only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopkeep.png
layout: provider
modified: '2026-07-21'
name: Shopkeep
nav: Providers
network: true
overview: 'Shopkeep is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Retail, Payments, and Small Business.


  Shopkeep''s developer surface includes support and 4 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.31
      facet: regulatory
      mean: 19.5
      score: 4.1
      weight: 0.15
    base: 6.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shopkeep/shopkeep-2026-09-02T155300.png
security:
- kind: domain-security
  name: Shopkeep Domain Security
  slug: shopkeep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shopkeep
tags:
- Company
- Point-of-Sale
- Retail
- Payments
- Small Business
- iPad
- Lightspeed
website: https://www.shopkeep.com
---
