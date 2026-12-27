---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.joinhonor.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.honorcare.com:443/ — a different registrable domain (joinhonor.com -> honorcare.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Blog
  url: https://www.honorcare.com:443/news/
- group: auth
  href: https://artifacts.apis.io/honor/security/honor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinhonor.com
- group: company
  title: ''
  type: Website
  url: https://www.honorcare.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/joinhonor
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/honor
created: '2026-07-03'
description: Honor (Honor Technology, Inc.) is a San Francisco-based home care company that pairs a high-touch, non-medical in-home care network for aging adults with a proprietary technology and operations platform - the Honor Care Platform - covering caregiver ("Care Pro") scheduling and matching, client care plans, visit management, and back-office operations. In August 2021 Honor acquired Home Instead, the world's largest senior home care franchise network, which now operates as a subsidiary of Honor; the Honor Care Platform powers both the Honor Care Network and Home Instead franchise offices. Honor exposes its platform to internal staff and to caregivers and families through the Honor Care Pro and Honor Family mobile apps and a client web portal. As of this writing Honor publishes NO public or partner developer API, developer portal, or API reference documentation - the platform is a closed, first-party care-delivery operations system rather than an API product. This entry is therefore
  a documentation stub kept for catalog completeness; it will be updated if Honor ever ships a documented public or partner API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/honor.png
layout: provider
modified: '2026-10-06'
name: Honor
nav: Providers
network: true
overview: 'Honor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Home Care, Senior Care, Aging, Health Tech, and Care Platform.


  Honor''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.74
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honor/honor-2026-07-25T221410.png
security:
- kind: domain-security
  name: Honor Domain Security
  slug: honor-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: honor
tags:
- Home Care
- Senior Care
- Aging
- Health Tech
- Care Platform
- Caregivers
- Home Instead
website: https://www.joinhonor.com
---
