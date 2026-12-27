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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Bureau of Consular Affairs Agentic Access
  operation_count: 18
  slug: bureau-of-consular-affairs-agentic-access
  summary_line: 18 operations · 3 acting
api_count: 1
apis:
- description: The CA Data Catalog provides access to datasets from the Bureau of Consular Affairs via the CKAN API. It includes passport issuance statistics, visa issuance data, adoption statistics, and other consu
  name: Bureau of Consular Affairs Data Catalog (CKAN API)
  slug: ca-data-catalog-ckan-api
- description: The State Department publishes travel advisory levels (Level 1-4) for every country. The machine-readable surface is an ArcGIS Online Feature Service on the bureau's own Esri tenant (R6wlO6UHmSzqm9Vs)
  name: Travel Advisories API
  slug: travel-advisories
- description: Annual and monthly passport issuance statistics published by the Bureau of Consular Affairs, available as downloadable datasets through the CA data catalog.
  name: Passport Issuance Statistics
  slug: passport-issuance-statistics
- description: Public ArcGIS Feature Service listing every U.S. embassy, consulate general, consular agency and virtual presence post, with address, telephone, after-hours emergency telephone, email, website and a p
  name: Embassy and Consulate Locations
  slug: embassy-and-consulate-locations
- description: 'Intercountry and U.S. adoption counts published as ArcGIS Feature Services. The bureau publishes roughly fifty of these — one per year from 1999 through 2022, for both intercountry adoptions and U.S. '
  name: Intercountry Adoption Statistics
  slug: intercountry-adoption-statistics
- baseURL: https://cadatacatalog.state.gov/api/3/action
  baseurl_source: declared
  description: Datastore queries over tabular resources.
  name: Bureau of Consular Affairs Datastore API
  slug: bureau-of-consular-affairs-datastore-api
- baseURL: https://cadatacatalog.state.gov/api/3/action
  baseurl_source: declared
  description: Read-only discovery actions (packages, groups, organizations, tags).
  name: Bureau of Consular Affairs Discovery API
  slug: bureau-of-consular-affairs-discovery-api
- baseURL: https://cadatacatalog.state.gov/api/3/action
  baseurl_source: declared
  description: Write actions (require API token).
  name: Bureau of Consular Affairs Write API
  slug: bureau-of-consular-affairs-write-api
artifact_total: 23
collections:
- collection_type: open
  name: CA Data Catalog (CKAN) Datastore API
  slug: open-bureau-of-consular-affairs-datastore-api
- collection_type: open
  name: CA Data Catalog (CKAN) Datastore Discovery API
  slug: open-bureau-of-consular-affairs-discovery-api
- collection_type: open
  name: CA Data Catalog (CKAN) Datastore Write API
  slug: open-bureau-of-consular-affairs-write-api
- collection_type: open
  name: CA Data Catalog (CKAN) API
  slug: open-bureau-of-consular-affairs
common:
- group: commercial
  href: https://artifacts.apis.io/bureau-of-consular-affairs/finops/bureau-of-consular-affairs-finops.yml
  title: ''
  type: FinOps
  url: finops/bureau-of-consular-affairs-finops.yml
- group: agent
  href: https://artifacts.apis.io/bureau-of-consular-affairs/agentic-access/bureau-of-consular-affairs-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bureau-of-consular-affairs-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bureau-of-consular-affairs/security/bureau-of-consular-affairs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bureau-of-consular-affairs-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bureau-of-consular-affairs/authentication/bureau-of-consular-affairs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bureau-of-consular-affairs-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bureau-of-consular-affairs
- group: company
  title: ''
  type: Website
  url: https://travel.state.gov/
- group: start
  title: ''
  type: Portal
  url: https://cadatacatalog.state.gov/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://travel.state.gov/content/travel/en/legal/privacy-policy.html
- group: other
  title: ''
  type: CKAN API
  url: https://cadatacatalog.state.gov/api/3/action/package_list
- group: other
  title: ''
  type: Statistics
  url: https://travel.state.gov/content/travel/en/legal/visa-law0/visa-statistics.html
- group: design
  href: https://artifacts.apis.io/bureau-of-consular-affairs/conventions/bureau-of-consular-affairs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bureau-of-consular-affairs-conventions.yml
- group: design
  href: https://artifacts.apis.io/bureau-of-consular-affairs/conformance/bureau-of-consular-affairs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bureau-of-consular-affairs-conformance.yml
- group: design
  href: https://artifacts.apis.io/bureau-of-consular-affairs/errors/bureau-of-consular-affairs-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bureau-of-consular-affairs-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bureau-of-consular-affairs/lifecycle/bureau-of-consular-affairs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bureau-of-consular-affairs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bureau-of-consular-affairs/data-model/bureau-of-consular-affairs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bureau-of-consular-affairs-data-model.yml
- group: build
  href: https://artifacts.apis.io/bureau-of-consular-affairs/packages/bureau-of-consular-affairs-packages.yml
  title: ''
  type: Packages
  url: packages/bureau-of-consular-affairs-packages.yml
- group: agent
  href: https://artifacts.apis.io/bureau-of-consular-affairs/llms/bureau-of-consular-affairs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bureau-of-consular-affairs-llms.txt
- group: other
  href: https://artifacts.apis.io/bureau-of-consular-affairs/overlays/bureau-of-consular-affairs-discovery-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bureau-of-consular-affairs-discovery-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bureau-of-consular-affairs/overlays/bureau-of-consular-affairs-datastore-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bureau-of-consular-affairs-datastore-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/bureau-of-consular-affairs/overlays/bureau-of-consular-affairs-write-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bureau-of-consular-affairs-write-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bureau-of-consular-affairs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-consular-affairs/plans/bureau-of-consular-affairs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bureau-of-consular-affairs-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bureau-of-consular-affairs/rate-limits/bureau-of-consular-affairs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bureau-of-consular-affairs-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/bureau-of-consular-affairs/security/bureau-of-consular-affairs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bureau-of-consular-affairs-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.state.gov/bureau-of-diplomatic-technology/vulnerability-disclosure-policy
- group: company
  title: ''
  type: About
  url: https://www.state.gov/bureaus-offices/under-secretary-for-management/bureau-of-consular-affairs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.state.gov/copyright-information
- group: other
  title: ''
  type: RSS
  url: https://travel.state.gov/_res/rss/TAsTWs.xml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-consular-affairs/terms/bureau-of-consular-affairs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bureau-of-consular-affairs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bureau-of-consular-affairs/eligibility/bureau-of-consular-affairs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bureau-of-consular-affairs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bureau-of-consular-affairs/data-license/bureau-of-consular-affairs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bureau-of-consular-affairs-data-license.yml
created: '2024-11-25'
description: The Bureau of Consular Affairs (CA) is a bureau of the United States Department of State responsible for administering laws, formulating regulations, and implementing policies related to consular services and immigration. CA provides travel advisories, passport and visa information, and publishes datasets through its data catalog accessible via the CKAN API.
finops:
- has_sources: false
  method: generated
  name: Bureau of Consular Affairs Finops
  primary_unit: request
  service_category: API
  slug: bureau-of-consular-affairs-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bureau-of-consular-affairs.png
layout: provider
modified: '2026-09-05'
name: Bureau of Consular Affairs
nav: Providers
network: true
overview: 'Bureau of Consular Affairs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Datastore API, Discovery API, Write API, and 5 more. Tagged areas include Federal Government, Passports, Travel, Travel Advisories, and Visa.


  The Bureau of Consular Affairs catalog on APIs.io includes 1 Spectral governance ruleset.


  Bureau of Consular Affairs'' developer surface includes authentication, developer portal, and 29 more developer resources.'
plans:
- name: Bureau of Consular Affairs Plans Pricing
  plan_count: 0
  slug: bureau-of-consular-affairs-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Bureau of Consular Affairs Rate Limits
  slug: bureau-of-consular-affairs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Bureau of Consular Affairs API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: bureau-of-consular-affairs-rules
score:
  band: thin
  composite: 36.3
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
    base: 34.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.3
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 32.0
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/bureau-of-consular-affairs/bureau-of-consular-affairs-2026-06-20T173807.png
security:
- kind: authentication
  name: Bureau of Consular Affairs Authentication
  slug: bureau-of-consular-affairs-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Bureau of Consular Affairs Domain Security
  slug: bureau-of-consular-affairs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bureau of Consular Affairs Vulnerability Disclosure
  slug: bureau-of-consular-affairs-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 3
skills:
- name: Check the U.S. travel advisory level for a country
  slug: bureau-of-consular-affairs-check-travel-advisory
  url: https://artifacts.apis.io/bureau-of-consular-affairs/skills/bureau-of-consular-affairs-check-travel-advisory.md
- name: Find the U.S. embassy or consulate serving a location
  slug: bureau-of-consular-affairs-find-embassy
  url: https://artifacts.apis.io/bureau-of-consular-affairs/skills/bureau-of-consular-affairs-find-embassy.md
- name: Search the CA Data Catalog and pull a dataset
  slug: bureau-of-consular-affairs-search-data-catalog
  url: https://artifacts.apis.io/bureau-of-consular-affairs/skills/bureau-of-consular-affairs-search-data-catalog.md
slug: bureau-of-consular-affairs
tags:
- Federal Government
- Passports
- Travel
- Travel Advisories
- Visa
website: https://travel.state.gov/
---
