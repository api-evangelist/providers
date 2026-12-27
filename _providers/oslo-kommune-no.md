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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: PxWeb JSON API behind Oslo kommune Statistikkbanken, listing statistical databases and tables (Befolkning, Inntekt, Boliger ...) that can be queried as JSON; the statistics bank page points users to t
  name: Oslo Statistikkbanken PxWeb API
  slug: statistikkbanken-pxweb-api
- description: Origo Dataplatform services (metadata/datasets, data-exporter, pipeline, status-api, permission API) at api.data.oslo.systems, consumed via the okdata-sdk and okdata-cli; anonymous requests are refuse
  name: Oslo Origo Dataplatform API
  slug: origo-dataplatform-api
artifact_total: 6
common:
- group: auth
  title: ''
  type: Security
  url: https://www.oslo.kommune.no/security-policy/
- group: auth
  href: https://artifacts.apis.io/oslo-kommune-no/well-known/oslo-kommune-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oslo-kommune-no-security.txt
- group: agent
  href: https://artifacts.apis.io/oslo-kommune-no/well-known/oslo-kommune-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oslo-kommune-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/oslo-kommune-no/hosts/oslo-kommune-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oslo-kommune-no-hosts.yml
- group: other
  href: https://artifacts.apis.io/oslo-kommune-no/vendors/oslo-kommune-no-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oslo-kommune-no-vendors.yml
- group: build
  href: https://artifacts.apis.io/oslo-kommune-no/packages/oslo-kommune-no-packages.yml
  title: ''
  type: SDKs
  url: packages/oslo-kommune-no-packages.yml
- group: build
  href: https://artifacts.apis.io/oslo-kommune-no/packages/oslo-kommune-no-packages.yml
  title: ''
  type: Packages
  url: packages/oslo-kommune-no-packages.yml
- group: auth
  href: https://artifacts.apis.io/oslo-kommune-no/security/oslo-kommune-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oslo-kommune-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oslo-kommune-no/security/oslo-kommune-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oslo-kommune-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oslo.kommune.no
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oslokommune
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oslo.kommune.no/personvern-og-informasjonskapsler/
- group: operate
  title: ''
  type: Support
  url: https://www.oslo.kommune.no/oxlo/kontakt-oss/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oslokommune/punkt-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/oslokommune/agentic-design-system
coverage:
  checked: '2026-11-10'
  detail: Oslo kommune exposes a live PxWeb JSON API behind Statistikkbanken but publishes no OpenAPI or other contract for it, and developer.oslo.kommune.no now says the page no longer exists; the Origo Dataplatform answers 403 anonymously.
  evidence:
  - status: 200
    url: https://statistikkbanken.oslo.kommune.no/statbank/api/v1/no/db1/
  - status: 200
    url: https://developer.oslo.kommune.no/
  - status: 403
    url: https://api.data.oslo.systems/metadata/datasets
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Oslo kommune (the City of Oslo, Norway) is the municipal government of Norway's capital. Its public machine-readable surface is Statistikkbanken, a PxWeb statistics bank whose PxWeb JSON API serves Oslo population, housing, income and welfare tables, plus the Origo Dataplatform (api.data.oslo.systems) used through the first-party okdata-sdk and okdata-cli Python packages, whose APIs require Keycloak credentials.
image: https://ukeweb-public.s3.dualstack.eu-central-1.amazonaws.com/assets/FallbackImage4.png
layout: provider
modified: '2026-11-10'
name: Oslo kommune
nav: Providers
network: true
overview: 'Oslo kommune is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Municipality, Norway, Open Data, and Statistics.


  Oslo kommune''s developer surface includes support and 14 more developer resources.'
plans:
- name: Oslo kommune Plans Pricing
  plan_count: 0
  slug: oslo-kommune-no-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Oslo kommune Rate Limits
  slug: oslo-kommune-no-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 13.3
      score: 15.9
      weight: 0.15
    base: 14.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.21
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 76.8
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oslo kommune Domain Security
  slug: oslo-kommune-no-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Oslo kommune Vulnerability Disclosure
  slug: oslo-kommune-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oslo-kommune-no
tags:
- Government
- Municipality
- Norway
- Open Data
- Statistics
- PX Web
- Public Sector
website: https://www.oslo.kommune.no
---
