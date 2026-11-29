---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: ITU Agentic Access
  operation_count: 20
  slug: itu-agentic-access
  summary_line: 20 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: Curated DataHub dashboard definitions.
  name: ITU Dashboards API
  slug: itu-dashboards-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: Indicator time series, by indicator, country and region aggregate.
  name: ITU Data API
  slug: itu-data-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: ICT Development Index composite scores.
  name: ITU IDI API
  slug: itu-idi-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: The indicator dictionary — categories, definitions, units and coverage.
  name: ITU Indicators API
  slug: itu-indicators-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: Dataset provenance and the owning ITU divisions.
  name: ITU Methodology API
  slug: itu-methodology-api
- baseURL: https://bbmaps.itu.int/functionproximity
  baseurl_source: contract
  description: Batch proximity scoring of coordinates against the ITU Interactive Transmission Map.
  name: ITU Proximity API
  slug: itu-proximity-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: Country and region reference data.
  name: ITU Reference API
  slug: itu-reference-api
- baseURL: https://api.datahub.itu.int/v2
  baseurl_source: declared
  description: Universal and Meaningful Connectivity targets and scores.
  name: ITU UMC API
  slug: itu-umc-api
artifact_total: 17
collections:
- collection_type: open
  name: ITU DataHub API
  slug: open-itu-datahub
- collection_type: open
  name: ITU Proximity to Fibre Node API
  slug: open-itu-proximity
common:
- group: other
  href: https://artifacts.apis.io/itu/overlays/itu-datahub-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/itu-datahub-overlay.yaml
- group: other
  href: https://artifacts.apis.io/itu/overlays/itu-proximity-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/itu-proximity-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/itu/agentic-access/itu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/itu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/itu/authentication/itu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/itu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/itu/security/itu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itu-domain-security.yml
- group: design
  href: https://artifacts.apis.io/itu/conventions/itu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/itu-conventions.yml
- group: design
  href: https://artifacts.apis.io/itu/errors/itu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itu/lifecycle/itu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/itu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/itu/conformance/itu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itu-conformance.yml
- group: design
  href: https://artifacts.apis.io/itu/data-model/itu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itu-data-model.yml
- group: build
  href: https://artifacts.apis.io/itu/examples/_index.yml
  title: ''
  type: Examples
  url: examples/_index.yml
- group: agent
  href: https://artifacts.apis.io/itu/mcp/itu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/itu-mcp.yml
- group: build
  href: https://artifacts.apis.io/itu/mcp/itu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/itu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/itu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/itu/llms/itu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itu-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://bbmaps.itu.int/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.itu.int/
- group: docs
  title: ''
  type: Documentation
  url: https://www.itu.int/en/ITU-T/publications/Pages/recs.aspx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ITUINT
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/itu
- group: company
  title: ''
  type: Blog
  url: https://www.itu.int/hub/
- group: operate
  title: ''
  type: Support
  url: https://www.itu.int/home/contact/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itu.int/en/about/Pages/terms-of-use.aspx
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itu.int/en/about/Pages/privacy-notice.aspx
- group: commercial
  href: https://artifacts.apis.io/itu/terms/itu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/itu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/itu/privacy/itu-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/itu-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/itu/data-license/itu-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/itu-data-license.yml
created: '2026-07-25'
description: 'The International Telecommunication Union (ITU) is the United Nations specialized agency for information and communication technologies, headquartered in Geneva and made up of 194 Member States plus roughly 1,000 sector members. It sits at the top of the global telecom value chain rather than inside it: ITU-R allocates the global radio spectrum and manages the master international frequency register and satellite filings, ITU-T publishes the Recommendations that define interoperable telecom networks, and ITU-D collects and publishes the world''s reference ICT statistics. Its market is Global by treaty. Its API posture is genuinely open but entirely undeclared: ITU operates real, anonymously callable HTTP APIs behind the DataHub statistics portal and behind an ITU-D "Proximity to Fibre Node" demonstration built on the ITU Broadband Maps, and neither requires a key, a login, or a partner agreement — but there is no developer portal, no api.itu.int, no published OpenAPI, no SDK,
  no terms of programmatic use, and the official ITU GitHub organization has zero public repositories. ITU is not a CAMARA participant and not a GSMA Open Gateway operator; network APIs are being standardised outside the UN system, and ITU''s role in that layer is limited to the IMT requirements framework rather than any callable interface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-26'
name: ITU
nav: Providers
network: true
overview: 'ITU publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Dashboards API, Data API, IDI API, and 5 more. Tagged areas include Telecommunications, Global, Regulator, Standards, and Spectrum.


  The ITU catalog on APIs.io includes 1 Spectral governance ruleset.


  ITU''s developer surface includes authentication, code examples, documentation, engineering blog, support, and 22 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: ITU API Rules
  rule_count: 62
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 3
  slug: itu-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 20.4
      score: 20.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.0
  coverage:
    artifact_dirs: 27
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 17.9
    developer_ergonomics: 37.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - global
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 20.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/itu/itu-2026-08-07T170931.png
security:
- kind: authentication
  name: ITU Authentication
  slug: itu-authentication
  summary_line: none/apiKey · 2 schemes
- kind: domain-security
  name: ITU Domain Security
  slug: itu-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Build a country connectivity scorecard from ITU
  slug: itu-country-connectivity-scorecard
- name: Score coordinates against ITU fibre infrastructure
  slug: itu-fibre-proximity-batch
- name: Look up an ITU ICT indicator for a country
  slug: itu-lookup-ict-indicator
slug: itu
tags:
- Telecommunications
- Global
- Regulator
- Standards
- Spectrum
- Satellite
- Broadband
- ICT Statistics
- Open Data
- United Nations
website: https://www.itu.int/
---
