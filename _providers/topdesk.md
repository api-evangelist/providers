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
api_count: 1
apis:
- description: REST API for managing TOPdesk incidents, changes, assets, persons, operators, locations, and other service management resources. Authentication uses application passwords (HTTP Basic) created per TOPd
  name: TOPdesk REST API
  slug: rest-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/topdesk/security/topdesk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/topdesk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/topdesk/security/topdesk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/topdesk-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TOPdesk
- group: company
  title: ''
  type: Website
  url: https://www.topdesk.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.topdesk.com
- group: start
  title: ''
  type: Documentation Portal
  url: https://www.topdesk.com/en/documentation-portal/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.topdesk.com/en/pricing/
- group: start
  title: ''
  type: Signup
  url: https://www.topdesk.com/en/free-trial/
- group: operate
  title: ''
  type: Support
  url: https://my.topdesk.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/topdesk
- group: company
  title: ''
  type: Blog
  url: https://www.topdesk.com/en/blog/feed/
created: '2026-05-11'
description: TOPdesk is a Netherlands-based service management vendor offering an ITSM and Enterprise Service Management platform used by IT, facilities, HR, and customer service teams for incident management, change management, asset management, self-service portals, and shared service workflows. The TOPdesk REST API uses application password authentication (basic auth) and exposes resources for incidents, changes, assets, persons, operators, and locations for building integrations against on-premises and SaaS TOPdesk environments.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/topdesk.png
layout: provider
modified: '2026-05-11'
name: TOPdesk
nav: Providers
network: true
overview: 'TOPdesk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ITSM, Enterprise Service Management, Help Desk, Incident Management, and Change Management.


  TOPdesk''s developer surface includes documentation, pricing, signup flow, support, engineering blog, and 6 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 15.1
      score: 16.7
      weight: 0.15
    base: 16.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 17.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/topdesk/topdesk-2026-06-20T195453.png
security:
- kind: domain-security
  name: TOPdesk Domain Security
  slug: topdesk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: TOPdesk Vulnerability Disclosure
  slug: topdesk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: topdesk
tags:
- ITSM
- Enterprise Service Management
- Help Desk
- Incident Management
- Change Management
- Asset Management
website: https://www.topdesk.com
---
