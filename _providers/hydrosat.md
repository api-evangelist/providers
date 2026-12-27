---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://stac.hydrosat.com
  baseurl_source: declared
  description: The Catalog API from Hydrosat — 2 operation(s) for catalog.
  name: Hydrosat Catalog API
  slug: hydrosat-catalog-api
- baseURL: https://stac.hydrosat.com
  baseurl_source: declared
  description: The Collections API from Hydrosat — 2 operation(s) for collections.
  name: Hydrosat Collections API
  slug: hydrosat-collections-api
- baseURL: https://stac.hydrosat.com
  baseurl_source: declared
  description: The Items API from Hydrosat — 2 operation(s) for items.
  name: Hydrosat Items API
  slug: hydrosat-items-api
- baseURL: https://stac.hydrosat.com
  baseurl_source: declared
  description: The Queryables API from Hydrosat — 2 operation(s) for queryables.
  name: Hydrosat Queryables API
  slug: hydrosat-queryables-api
- baseURL: https://stac.hydrosat.com
  baseurl_source: declared
  description: The Search API from Hydrosat — 1 operation(s) for search.
  name: Hydrosat Search API
  slug: hydrosat-search-api
artifact_total: 14
collections:
- collection_type: open
  name: Hydrosat STAC Catalog API
  slug: open-hydrosat-catalog-api
- collection_type: open
  name: Hydrosat STAC Catalog Collections API
  slug: open-hydrosat-collections-api
- collection_type: open
  name: Hydrosat STAC Catalog Items API
  slug: open-hydrosat-items-api
- collection_type: open
  name: Hydrosat STAC Catalog Queryables API
  slug: open-hydrosat-queryables-api
- collection_type: open
  name: Hydrosat STAC Catalog Search API
  slug: open-hydrosat-search-api
common:
- group: agent
  href: https://artifacts.apis.io/hydrosat/mcp/hydrosat-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hydrosat-mcp.yml
- group: other
  href: https://artifacts.apis.io/hydrosat/overlays/hydrosat-stac-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hydrosat-stac-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://discover.hydrosat.com/
- group: docs
  title: ''
  type: Documentation
  url: https://satdocs.hydrosat.com/
- group: docs
  title: ''
  type: APIReference
  url: https://satdocs.hydrosat.com/stac-api-reference-and-specification
- group: start
  title: ''
  type: GettingStarted
  url: https://satdocs.hydrosat.com/stac-api-how-to-guides
- group: auth
  href: https://artifacts.apis.io/hydrosat/authentication/hydrosat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydrosat-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hydrosat/llms/hydrosat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrosat-llms.txt
- group: design
  href: https://artifacts.apis.io/hydrosat/lifecycle/hydrosat-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hydrosat-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hydrosat.com/
- group: operate
  href: https://artifacts.apis.io/hydrosat/changelog/hydrosat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hydrosat-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hydrosat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://hydrosat.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://hydrosat.com/stories-blogs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hydrosat
- group: start
  title: ''
  type: SignUp
  url: https://discover.hydrosat.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydrosat.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/hydrosat/security/hydrosat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrosat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hydrosat.com/
- group: other
  href: https://artifacts.apis.io/hydrosat/privacy/hydrosat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hydrosat-privacy-policy.yml
created: '2026-07-17'
description: Hydrosat delivers thermal infrared satellite data and analytics for monitoring resources and detecting change, combining thermal-infrared imaging, proprietary algorithms, and field-tested expertise to support food security, water security, and industrial monitoring across 60+ countries. Its Discovery platform exposes a STAC-compliant (SpatioTemporal Asset Catalog) API at stac.hydrosat.com serving VZ-1 (Van Zyl-01) thermal and VNIR imagery at processing levels L1A, L1B, and L2, accessible via the Discovery Portal web app, direct download, or the OAuth2-protected STAC API. Products include the IrriWatch irrigation-planning tool and water/crop management solutions.
image: https://hydrosat.com/wp-content/uploads/2024/06/Field-Irrigation-Planning-2.png
layout: provider
modified: '2026-07-19'
name: Hydrosat
nav: Providers
network: true
overview: 'Hydrosat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Catalog API, Collections API, Items API, and 2 more. Tagged areas include Company, Satellite Imagery, Thermal Infrared, Geospatial, and Earth Observation.


  The Hydrosat catalog on APIs.io includes 1 Spectral governance ruleset.


  Hydrosat''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 13 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Hydrosat API Rules
  rule_count: 41
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 6
  slug: hydrosat-rules
score:
  band: developing
  composite: 41.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 41.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 41.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/hydrosat/hydrosat-2026-07-25T221835.png
security:
- kind: authentication
  name: Hydrosat Authentication
  slug: hydrosat-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Hydrosat Domain Security
  slug: hydrosat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Search Hydrosat STAC imagery
  slug: hydrosat-search-imagery
  url: https://artifacts.apis.io/hydrosat/skills/hydrosat-search-imagery.md
slug: hydrosat
tags:
- Company
- Satellite Imagery
- Thermal Infrared
- Geospatial
- Earth Observation
- Remote Sensing
- STAC
- Agriculture
- Water Management
- Data
website: https://hydrosat.com/
---
