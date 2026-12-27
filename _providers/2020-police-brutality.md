---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: 2020 Police Brutality Agentic Access
  operation_count: 3
  slug: 2020-police-brutality-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://raw.githubusercontent.com/2020PB/police-brutality/data_build
  baseurl_source: declared
  description: Police brutality incident records from the 2020 George Floyd protests
  name: 2020 Police Brutality Incidents API
  slug: 2020-police-brutality-incidents-api
artifact_total: 28
collections:
- collection_type: open
  name: 2020 Police Brutality Incidents API
  slug: open-2020-police-brutality-incidents-api
- collection_type: open
  name: 2020 Police Brutality API
  slug: open-2020-police-brutality
common:
- group: commercial
  href: https://artifacts.apis.io/2020-police-brutality/plans/2020-police-brutality-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/2020-police-brutality-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/2020-police-brutality/rate-limits/2020-police-brutality-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/2020-police-brutality-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/2020-police-brutality/finops/2020-police-brutality-finops.yml
  title: ''
  type: FinOps
  url: finops/2020-police-brutality-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/2020PB/police-brutality/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/2020PB/police-brutality/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/2020PB/police-brutality/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/2020PB/police-brutality/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/2020-police-brutality/agentic-access/2020-police-brutality-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/2020-police-brutality-agentic-access.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/2020PB
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/2020PB/police-brutality
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/2020PB/police-brutality/blob/main/README.md
- group: design
  href: https://artifacts.apis.io/2020-police-brutality/rules/2020-police-brutality-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/2020-police-brutality-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/2020-police-brutality/vocabulary/2020-police-brutality-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/2020-police-brutality-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/2020-police-brutality/data-license/2020-police-brutality-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/2020-police-brutality-data-license.yml
created: '2024-11-13'
description: This repository accumulates and contextualizes evidence of police brutality during the 2020 George Floyd protests. The goal is to assist journalists, politicians, prosecutors, activists and concerned individuals who can use the evidence accumulated here for political campaigns, news reporting, public education and prosecution of criminal police officers.
examples:
- key_count: 4
  name: 2020 Police Brutality Incident Collection Example
  slug: 2020-police-brutality-incident-collection-example
- key_count: 11
  name: 2020 Police Brutality Incident Example
  slug: 2020-police-brutality-incident-example
features:
- description: Documented evidence of police brutality with descriptions, dates, locations, and source links
  name: Incident Documentation
- description: GPS geolocation coordinates for each incident, enabling geographic analysis
  name: Location Data
- description: Categorical tags classifying incident types (foam-bullet, tear-gas, pepper-spray, etc.)
  name: Tag Classification
- description: Data available in JSON (v1 and v2) and CSV formats for different use cases
  name: Multiple Data Formats
- description: Each incident includes links to source documentation for verification
  name: Source Verification
- description: MIT licensed open dataset available for public use
  name: Open Data
finops:
- has_sources: false
  method: generated
  name: 2020 Police Brutality Finops
  primary_unit: request
  service_category: API
  slug: 2020-police-brutality-finops
  template: true
image: /assets/icons/2020-police-brutality.png
json_schemas:
- name: IncidentCollection
  property_count: 4
  slug: 2020-police-brutality-incident-collection
- name: Incident
  property_count: 11
  slug: 2020-police-brutality-incident
json_structures:
- name: 2020 Police Brutality Incident Collection Structure
  property_count: 4
  slug: 2020-police-brutality-incident-collection-structure
- name: 2020 Police Brutality Incident Structure
  property_count: 11
  slug: 2020-police-brutality-incident-structure
jsonld:
- class_count: 5
  name: 2020 Police Brutality Context
  property_count: 11
  slug: 2020-police-brutality-context
layout: provider
modified: '2026-05-19'
name: 2020 Police Brutality
nav: Providers
network: true
overview: '2020 Police Brutality is listed with 1 API on the [APIs.io](https://apis.io/) network: Incidents API. Tagged areas include Brutality, Civil Rights, Policing, and Public Data.


  The 2020 Police Brutality catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  2020 Police Brutality''s developer surface includes documentation and 13 more developer resources.'
plans:
- name: 2020 Police Brutality Plans Pricing
  plan_count: 3
  slug: 2020-police-brutality-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: 2020 Police Brutality Rate Limits
  slug: 2020-police-brutality-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: 2020 Police Brutality — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: 2020-police-brutality-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: 2020 Police Brutality API Rules
  rule_count: 23
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 10
  slug: 2020-police-brutality-spectral-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 13.3
      score: 4.9
      weight: 0.15
    - against: base
      contribution: 2.64
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 23.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 27.3
    contract_quality: 30.6
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 50.0
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/2020-police-brutality/2020-police-brutality-2026-06-20T162626.png
slug: 2020-police-brutality
tags:
- Brutality
- Civil Rights
- Policing
- Public Data
use_cases:
- description: Investigative journalists use incident data for news reporting on police conduct
  name: Journalism and Reporting
- description: Prosecutors and civil rights attorneys use evidence for criminal and civil cases
  name: Legal Proceedings
- description: Researchers study patterns in police use of force during protests
  name: Academic Research
- description: Activists and policymakers use data to support police reform campaigns
  name: Policy Advocacy
- description: Organizations use the data to educate the public about police brutality
  name: Public Education
- description: Researchers map incidents by location to identify geographic patterns
  name: Geographic Analysis
---
