---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://mobileiron.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.ivanti.com/company/history/mobileiron?miredirect — a different registrable domain (mobileiron.com -> ivanti.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mobileiron/security/mobileiron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobileiron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mobileiron.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.ivanti.com/support/product-documentation
- group: operate
  title: ''
  type: Support
  url: https://www.ivanti.com/support
- group: operate
  title: ''
  type: CommunityForum
  url: https://forums.ivanti.com/
created: '2026-07-17'
description: MobileIron was a pioneer in mobile device management (MDM) and enterprise mobility management (EMM), later unified endpoint management (UEM), securing mobile devices, applications, and content for enterprises with capabilities such as Zero Sign-On, Mobile Threat Defense, and secure connectivity. Backed by Norwest Venture Partners, the company was acquired by Ivanti on December 1, 2020, and its platform capabilities are now delivered inside the Ivanti product suite. The mobileiron.com domain now redirects to Ivanti, and MobileIron no longer operates an independent developer or public API program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mobileiron.png
layout: provider
modified: '2026-07-20'
name: MobileIron
nav: Providers
network: true
overview: 'MobileIron is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Device Management, Enterprise Mobility Management, Unified Endpoint Management, and Mobile Security.


  MobileIron''s developer surface includes documentation, support, and 3 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 7.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mobileiron/mobileiron-2026-08-07T183850.png
security:
- kind: domain-security
  name: MobileIron Domain Security
  slug: mobileiron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mobileiron
tags:
- Company
- Mobile Device Management
- Enterprise Mobility Management
- Unified Endpoint Management
- Mobile Security
- Endpoint Security
- Acquired
website: https://mobileiron.com
---
