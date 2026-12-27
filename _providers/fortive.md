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
  href: https://artifacts.apis.io/fortive/security/fortive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fortive.com
- group: start
  title: ''
  type: Portal
  url: https://www.fortive.com/companies
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fortive
created: '2026-05-04'
description: Fortive Corporation is a Fortune 500 diversified industrial technology conglomerate headquartered in Everett, Washington. The company operates across two main segments, Advanced Healthcare Solutions and Intelligent Operating Solutions, providing essential technologies for medical device safety, radiation protection, workflow automation, hazard detection, and predictive maintenance through its operating companies. This repository captures any APIs, developer tools, and machine-readable API artifacts associated with Fortive at the parent company level. Most APIs and developer resources are maintained by Fortive's individual operating companies.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fortive.png
layout: provider
modified: '2026-05-04'
name: Fortive
nav: Providers
network: true
overview: 'Fortive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Industrial Technology, Health Tech, Automation, and Conglomerate.


  Fortive''s developer surface includes developer portal and 3 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 6.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.88
  coverage:
    artifact_dirs: 4
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 42.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fortive/fortive-2026-06-20T181441.png
security:
- kind: domain-security
  name: Fortive Domain Security
  slug: fortive-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fortive
tags:
- Fortune 500
- Industrial Technology
- Health Tech
- Automation
- Conglomerate
website: https://www.fortive.com
---
