---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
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
    cli: quarter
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
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The core open-source Tuva dbt package that transforms healthcare data from the Tuva Input Layer into the Tuva Core Data Model and Data Marts, including data-quality tests, normalization, claims prepro
  name: The Tuva Project (dbt package)
  slug: the-tuva-project
- description: An open-source Python utility that flattens nested HL7 FHIR JSON (bundles / resources) into tabular CSV files so FHIR-sourced data can be loaded and mapped into the Tuva Input Layer. A command-line da
  name: FHIR Inferno
  slug: fhir-inferno
- description: 'A family of open-source dbt connector projects (Medicare CCLF, BCDA, CMS synthetic, Aetna, BCBS, and a connector template, plus a FHIR preprocessing connector) that map raw claims, EHR, ADT, and FHIR '
  name: Tuva Connectors
  slug: tuva-connectors
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The config API from Tuva Health — 1 operation(s) for config.
  name: Tuva Health Config API
  slug: tuva-health-config-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The data-sources API from Tuva Health — 1 operation(s) for data-sources.
  name: Tuva Health Data Sources API
  slug: tuva-health-data-sources-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The health-check API from Tuva Health — 1 operation(s) for health-check.
  name: Tuva Health Check API
  slug: tuva-health-health-check-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The matches API from Tuva Health — 1 operation(s) for matches.
  name: Tuva Health Matches API
  slug: tuva-health-matches-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The person-records API from Tuva Health — 2 operation(s) for person-records.
  name: Tuva Health Person Records API
  slug: tuva-health-person-records-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The persons API from Tuva Health — 2 operation(s) for persons.
  name: Tuva Health Persons API
  slug: tuva-health-persons-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The potential-matches API from Tuva Health — 2 operation(s) for potential-matches.
  name: Tuva Health Potential Matches API
  slug: tuva-health-potential-matches-api
- baseURL: https://{tuva-empi-host}/api/v1
  baseurl_source: declared
  description: The users API from Tuva Health — 2 operation(s) for users.
  name: Tuva Health Users API
  slug: tuva-health-users-api
artifact_total: 20
common:
- group: operate
  href: https://artifacts.apis.io/tuva-health/rate-limits/tuva-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tuva-health-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tuvahealth.com/news
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/tuva-health/tuva/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/tuva-health/capabilities/tuva-health-capability-edges.yml
  title: Tuva Health Business Capability Map
  type: CapabilityMap
  url: capabilities/tuva-health-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/tuva-health/tuva/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/tuva-health/tuva/releases
- group: auth
  href: https://artifacts.apis.io/tuva-health/security/tuva-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tuva-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tuvahealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://thetuvaproject.com
- group: docs
  title: ''
  type: Documentation
  url: https://thetuvaproject.com/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://thetuvaproject.com/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tuva-health
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tuva-health
- group: build
  title: ''
  type: Package
  url: https://hub.getdbt.com/tuva-health/the_tuva_project/latest/
- group: build
  href: https://artifacts.apis.io/tuva-health/packages/tuva-health-packages.yml
  title: ''
  type: Packages
  url: packages/tuva-health-packages.yml
- group: build
  href: https://artifacts.apis.io/tuva-health/packages/tuva-health-packages.yml
  title: ''
  type: SDKs
  url: packages/tuva-health-packages.yml
- group: design
  href: https://artifacts.apis.io/tuva-health/data-model/tuva-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tuva-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/tuva-health/conformance/tuva-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tuva-health-conformance.yml
- group: operate
  href: https://artifacts.apis.io/tuva-health/changelog/tuva-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tuva-health-changelog.yml
- group: agent
  href: https://artifacts.apis.io/tuva-health/llms/tuva-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tuva-health-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://thetuvaproject.substack.com
- group: operate
  title: ''
  type: Support
  url: https://www.tuvahealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tuvahealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tuvahealth.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://tuva-health.github.io/tuva_empi/api-docs/
- group: auth
  href: https://artifacts.apis.io/tuva-health/authentication/tuva-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tuva-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/tuva-health/conventions/tuva-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tuva-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/tuva-health/lifecycle/tuva-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tuva-health-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://tuva-health.github.io/tuva_empi/docs/releases
- group: start
  href: https://artifacts.apis.io/tuva-health/sandbox/tuva-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tuva-health-sandbox.yml
- group: build
  href: https://artifacts.apis.io/tuva-health/cli/tuva-health-cli.yml
  title: ''
  type: CLI
  url: cli/tuva-health-cli.yml
- group: commercial
  href: https://artifacts.apis.io/tuva-health/plans/tuva-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tuva-health-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tuva-health/overlays/tuva-health-empi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tuva-health-empi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tuva-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Community
  url: https://thetuvaproject.com/community/community-overview
- group: commercial
  href: https://artifacts.apis.io/tuva-health/terms/tuva-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tuva-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tuva-health/privacy/tuva-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tuva-health-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/tuva-health/deprecation/tuva-health-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tuva-health-deprecation-policy.yml
- group: docs
  href: https://artifacts.apis.io/tuva-health/ai-preferences/tuva-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tuva-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tuva-health/data-license/tuva-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tuva-health-data-license.yml
created: '2026-07-24'
description: 'Tuva Health, Inc. is a United States healthcare data company behind The Tuva Project, an open-source, warehouse-native data-transformation platform that harmonizes, validates, normalizes, and enriches raw healthcare data - medical and pharmacy claims, EHR clinical data, ADT feeds, and HL7 FHIR sources - into an analytics-ready Core Data Model and a library of Data Marts (AHRQ measures, readmissions, quality measures, chronic conditions, CCSR, pharmacy). It is delivered primarily as a dbt package plus Python utilities (FHIR Inferno) and a family of source connectors that run inside the customer''s own cloud data warehouse - Snowflake, Databricks, Google BigQuery, Amazon Redshift, or Microsoft Fabric - rather than as a hosted service. Tuva is not a FHIR API vendor: FHIR R4 is a supported input format that Tuva flattens and maps into its Input Layer, not a live FHIR server it operates. It does ship one HTTP API - Tuva EMPI, an Apache-2.0 enterprise master patient index with a
  documented OpenAPI 3.0.3 contract - but that too is customer-deployed from OCI images, so there is no Tuva-operated API host. The company pairs the open-source project with a commercial Core Platform and named services. Home market is the United States.'
finops:
- has_sources: true
  method: derived
  name: Tuva Health Finops
  primary_unit: ''
  service_category: ''
  slug: tuva-health-finops
  template: true
image: https://www.tuvahealth.com/img/TuvaHealthLogo-White@4x.png
layout: provider
modified: '2026-10-06'
name: Tuva Health
nav: Providers
network: true
overview: 'Tuva Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Config API, Data Sources API, Check API, and 8 more. Tagged areas include Healthcare, United States, Health Data, FHIR, and Interoperability.


  The Tuva Health catalog on APIs.io includes 1 Spectral governance ruleset.


  Tuva Health''s developer surface includes engineering blog, documentation, getting-started guide, changelog, support, API reference, authentication, and 33 more developer resources.'
plans:
- name: Tuva Health Plans Pricing
  plan_count: 0
  slug: tuva-health-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Tuva Health Rate Limits
  slug: tuva-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Tuva Health API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: tuva-health-rules
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 12.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.62
  coverage:
    artifact_dirs: 38
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 31.8
    contract_quality: 40.3
    developer_ergonomics: 80.8
    discoverability: 64.3
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 46.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tuva-health/tuva-health-2026-08-17T082502.png
security:
- kind: authentication
  name: Tuva Health Authentication
  slug: tuva-health-authentication
  summary_line: openIdConnect · 1 scheme
- kind: domain-security
  name: Tuva Health Domain Security
  slug: tuva-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Configure Tuva EMPI matching and import person records
  slug: tuva-health-empi-configure-and-import
  url: https://artifacts.apis.io/tuva-health/skills/tuva-health-empi-configure-and-import.md
- name: Export Tuva EMPI persons and administer users
  slug: tuva-health-empi-export-and-administer
  url: https://artifacts.apis.io/tuva-health/skills/tuva-health-empi-export-and-administer.md
- name: Review and adjudicate Tuva EMPI potential matches
  slug: tuva-health-empi-review-potential-matches
  url: https://artifacts.apis.io/tuva-health/skills/tuva-health-empi-review-potential-matches.md
slug: tuva-health
tags:
- Healthcare
- United States
- Health Data
- FHIR
- Interoperability
- Data Analytics
- Data Transformation
- Claims
- Open Source
- dbt
- EMPI
- Patient Matching
website: https://www.tuvahealth.com
---
