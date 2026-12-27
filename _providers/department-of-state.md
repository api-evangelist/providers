---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - finops
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 93
  human_in_the_loop: 0
  name: Department of State Agentic Access
  operation_count: 158
  slug: department-of-state-agentic-access
  summary_line: 158 operations · 93 acting
api_count: 5
apis:
- description: A RESTful, OPDS Catalog 1.1 feed of the Foreign Relations of the United States series — the official documentary record of major U.S. foreign policy decisions — published by the Office of the Historia
  name: Office of the Historian Ebook Catalog API
  slug: historian-ebook-catalog-api
- description: The Department's Project Open Data catalog, served as a single machine-readable DCAT-US 3.0 document at https://www.state.gov/data.json. 397 dataset entries covering Foreign Relations metadata, Humani
  name: Department of State Open Data Catalog
  slug: open-data-catalog
- description: Country-by-country travel advisories (Levels 1-4) issued by the Bureau of Consular Affairs, with RSS distribution.
  name: State Department Travel Advisories
  slug: travel-advisories
- description: Per-country pages covering entry/exit requirements, local laws, safety, health, and U.S. embassy contacts.
  name: Country Information Pages
  slug: country-information
- description: Voluntary enrollment system for U.S. citizens traveling or residing abroad to receive embassy alerts.
  name: Smart Traveler Enrollment Program (STEP)
  slug: smart-traveler-enrollment-program
- description: Reference information on nonimmigrant and immigrant visa categories, processing times, and reciprocity schedules.
  name: U.S. Visa Information
  slug: visa-information
- description: Public-facing passport application, renewal, and status-check resources from the Bureau of Consular Affairs.
  name: U.S. Passport Services
  slug: passport-services
- description: Department-wide policy and procedural manuals issued by the Office of Directives Management.
  name: Foreign Affairs Manual (FAM) and Handbook (FAH)
  slug: foreign-affairs-manual
- description: Government-internal name-check system used during visa and passport adjudication. Referenced here for completeness; no public API.
  name: ConsularLookout (CLASS)
  provenance: unpublished
  slug: consular-lookout-class
- description: State Department-wide enterprise case-management platform. Internal system; referenced here for organizational completeness.
  name: eCASE Enterprise Case Management
  slug: ecase
- description: Public datasets published by the State Department through the federal open-data catalog.
  name: State Department Open Data on data.gov
  slug: state-data-gov
- description: 'The public WordPress REST API (wp-json) of the Department of State website at www.state.gov: the route index of the site''s content management system, catalogued as one site surface rather than as sepa'
  name: Department of State Website (WordPress REST)
  slug: state-gov-website-wordpress-rest
artifact_total: 35
common:
- group: commercial
  href: https://artifacts.apis.io/department-of-state/finops/department-of-state-finops.yml
  title: ''
  type: FinOps
  url: finops/department-of-state-finops.yml
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/USStateDept
- group: company
  title: ''
  type: Blog
  url: https://www.state.gov/blogs
- group: other
  title: ''
  type: X
  url: https://x.com/StateDept
- group: agent
  href: https://artifacts.apis.io/department-of-state/agentic-access/department-of-state-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/department-of-state-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/department-of-state/authentication/department-of-state-authentication.yml
  title: ''
  type: Authentication
  url: authentication/department-of-state-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.state.gov/
- group: auth
  href: https://artifacts.apis.io/department-of-state/security/department-of-state-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/department-of-state-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/usstatedept
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/statedept
- group: start
  title: ''
  type: Portal
  url: https://www.state.gov/
- group: start
  title: ''
  type: Portal
  url: https://travel.state.gov/
- group: docs
  title: ''
  type: Reference
  url: https://fam.state.gov/
- group: docs
  href: https://artifacts.apis.io/department-of-state/openapi/_original/department-of-state-state-gov-content-openapi.yml
  title: state.gov Content API (derived)
  type: OpenAPI
  url: openapi/_original/department-of-state-state-gov-content-openapi.yml
- group: docs
  href: https://artifacts.apis.io/department-of-state/json-schema/_index.yml
  title: ''
  type: JSONSchema
  url: json-schema/_index.yml
- group: design
  href: https://artifacts.apis.io/department-of-state/conventions/department-of-state-conventions.yml
  title: ''
  type: Conventions
  url: conventions/department-of-state-conventions.yml
- group: design
  href: https://artifacts.apis.io/department-of-state/errors/department-of-state-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/department-of-state-problem-types.yml
- group: design
  href: https://artifacts.apis.io/department-of-state/data-model/department-of-state-data-model.yml
  title: ''
  type: DataModel
  url: data-model/department-of-state-data-model.yml
- group: design
  href: https://artifacts.apis.io/department-of-state/lifecycle/department-of-state-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/department-of-state-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/department-of-state/conformance/department-of-state-conformance.yml
  title: ''
  type: Conformance
  url: conformance/department-of-state-conformance.yml
- group: build
  href: https://artifacts.apis.io/department-of-state/packages/department-of-state-packages.yml
  title: ''
  type: Packages
  url: packages/department-of-state-packages.yml
- group: agent
  href: https://artifacts.apis.io/department-of-state/mcp/department-of-state-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/department-of-state-mcp.yml
- group: agent
  href: https://artifacts.apis.io/department-of-state/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/department-of-state/llms/department-of-state-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/department-of-state-llms.txt
- group: operate
  href: https://artifacts.apis.io/department-of-state/rate-limits/department-of-state-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/department-of-state-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/department-of-state/plans/department-of-state-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/department-of-state-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/department-of-state/security/department-of-state-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/department-of-state-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.state.gov/bureau-of-diplomatic-technology/vulnerability-disclosure-policy
- group: docs
  title: ''
  type: Documentation
  url: https://history.state.gov/developer/catalog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://history.state.gov/developer
- group: docs
  title: ''
  type: APIReference
  url: https://www.state.gov/wp-json/
- group: operate
  title: ''
  type: Support
  url: https://www.state.gov/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.state.gov/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.state.gov/copyright-information
- group: other
  title: ''
  type: OpenData
  url: https://www.state.gov/data.json
- group: commercial
  href: https://artifacts.apis.io/department-of-state/terms/department-of-state-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/department-of-state-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/department-of-state/privacy/department-of-state-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/department-of-state-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/department-of-state/data-license/department-of-state-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/department-of-state-data-license.yml
created: '2024-12-03'
description: 'The U.S. Department of State leads U.S. foreign policy, conducts diplomacy with foreign governments, issues U.S. passports and visas, supports U.S. citizens abroad, and publishes country-specific information and travel advisories. It operates no unified developer portal and issues no API keys, but it does serve several real, anonymous, machine-readable surfaces: the state.gov Content API at https://www.state.gov/wp-json, where 473 WordPress REST routes expose press releases, briefings, reports, biographies, bureaus and country and policy content as structured JSON with no credential; the Office of the Historian Ebook Catalog API, an OPDS Catalog 1.1 feed of the Foreign Relations of the United States series and the only surface the Department documents on a developer page of its own; a DCAT-US 3.0 open data catalog of 397 datasets at https://www.state.gov/data.json; and the Travel Advisories RSS feed. Discovery is the weak point rather than supply — none of the nine State hosts
  probed serves any /.well-known/ document, three of the four State APIs listed in the federal inventory have been retired without notice, and travel.state.gov and the Bureau of Consular Affairs data catalog refuse non-browser clients outright.'
finops:
- has_sources: false
  method: generated
  name: Department of State Finops
  primary_unit: request
  service_category: API
  slug: department-of-state-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/department-of-state.png
json_schemas:
- name: state_biography
  property_count: 28
  slug: department-of-state-state-biography
- name: state_briefing
  property_count: 28
  slug: department-of-state-state-briefing
- name: state_bureau
  property_count: 29
  slug: department-of-state-state-bureau
- name: state_country
  property_count: 27
  slug: department-of-state-state-country
- name: state_ext_content
  property_count: 27
  slug: department-of-state-state-ext-content
- name: state_people
  property_count: 26
  slug: department-of-state-state-people
- name: state_policy_issue
  property_count: 31
  slug: department-of-state-state-policy-issue
- name: state_press_release
  property_count: 30
  slug: department-of-state-state-press-release
- name: state_report
  property_count: 31
  slug: department-of-state-state-report
- name: state_trip_travel
  property_count: 27
  slug: department-of-state-state-trip-travel
jsonld:
- class_count: 0
  name: State Context
  property_count: 5
  slug: state-context
layout: provider
mcp_servers:
- description: No Model Context Protocol server is published by the Department of State. Searched the Department's own hosts, its two GitHub organizations (usstatedept, HistoryAtState) and the public MCP registries;
  name: Department of State MCP Server
  slug: department-of-state
modified: '2026-09-16'
name: Department of State
nav: Providers
network: true
overview: 'Department of State publishes 5 API contracts indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Foreign Affairs, Travel, Consular, and Visa.


  The Department of State catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Department of State''s developer surface includes engineering blog, authentication, developer portal, documentation, API reference, support, and 32 more developer resources.'
plans:
- name: Department of State Plans Pricing
  plan_count: 0
  slug: department-of-state-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Department of State Rate Limits
  slug: department-of-state-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: Department of State — state rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: state-rules
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.6
  coverage:
    artifact_dirs: 30
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 43.6
    discoverability: 53.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 29.6
  provenance:
    agentic_access: derived
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/department-of-state/department-of-state-2026-10-11T103654.png
security:
- kind: authentication
  name: Department of State Authentication
  slug: department-of-state-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: Department of State Domain Security
  slug: department-of-state-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Department of State Vulnerability Disclosure
  slug: department-of-state-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 3
skills:
- name: Look up Department of State country and policy content
  slug: department-of-state-country-and-policy-lookup
  url: https://artifacts.apis.io/department-of-state/skills/department-of-state-country-and-policy-lookup.md
- name: Search and download the Foreign Relations of the United States series
  slug: department-of-state-frus-ebook-catalog
  url: https://artifacts.apis.io/department-of-state/skills/department-of-state-frus-ebook-catalog.md
- name: Track Department of State press releases and briefings
  slug: department-of-state-track-press-releases
  url: https://artifacts.apis.io/department-of-state/skills/department-of-state-track-press-releases.md
slug: department-of-state
tags:
- Federal Government
- Foreign Affairs
- Travel
- Consular
- Visa
- Passports
website: https://www.state.gov/
---
