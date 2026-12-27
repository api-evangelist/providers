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
- group: other
  href: https://artifacts.apis.io/amee/hosts/amee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amee-hosts.yml
- group: build
  href: https://artifacts.apis.io/amee/packages/amee-packages.yml
  title: ''
  type: SDKs
  url: packages/amee-packages.yml
- group: build
  href: https://artifacts.apis.io/amee/packages/amee-packages.yml
  title: ''
  type: Packages
  url: packages/amee-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AMEE
- group: auth
  href: https://artifacts.apis.io/amee/security/amee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amee-domain-security.yml
- group: other
  title: ''
  type: Wikipedia
  url: https://en.wikipedia.org/wiki/Avoiding_Mass_Extinctions_Engine
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/amee
coverage:
  detail: AMEE was acquired by Pi (PredictX) around 2015-2016 and no longer operates; www.amee.net now serves an unrelated conference site.
  evidence:
  - status: 200
    url: https://www.amee.net
  reason: defunct
  state: none
created: '2026-07-17'
description: AMEE (Avoiding Mass Extinctions Engine, also styled Avoidance of Mass Extinctions Engine) was a London-based environmental-intelligence company founded around 2005 by Gavin Starks out of UK firm Dgen. It ran an open web-service API and cloud database that standardized carbon-emissions and energy-consumption data across 150+ countries, letting applications apply government emission factors to tracked activities. AMEE powered carbon calculators and footprinting for clients including Google, Morgan Stanley, Radiohead, Sun Microsystems, and UK and Irish government programs (notably the Act on CO2 campaign). It raised roughly $7.5M from Union Square Ventures, OATV (O'Reilly AlphaTech Ventures), The Accelerator Group, and Amadeus Capital Partners. AMEE was acquired by Pi (PredictX) in late 2015 / early 2016 and no longer operates as an independent company; the amee.com domain currently returns HTTP 502 with no live API or developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amee.png
layout: provider
modified: '2026-07-17'
name: AMEE
nav: Providers
network: true
overview: AMEE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Carbon, Emissions, Energy Data, and Sustainability.
random_paper: 8
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amee/amee-2026-12-08T192119.png
security:
- kind: domain-security
  name: AMEE Domain Security
  slug: amee-domain-security
  summary_line: no transport/DNS hardening detected
slug: amee
tags:
- Company
- Carbon
- Emissions
- Energy Data
- Sustainability
- Open Data
- Environmental Intelligence
- Defunct
---
