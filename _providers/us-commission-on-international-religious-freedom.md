---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The US Commission on International Religious Freedom (USCIRF) is an independent, bipartisan federal government commission created by the International Religious Freedom Act of 1998 that monitors relig
  name: US Commission on International Religious Freedom
  slug: us-commission-on-international-religious-freedom
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/us-commission-on-international-religious-freedom/plans/us-commission-on-international-religious-freedom-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/us-commission-on-international-religious-freedom-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/us-commission-on-international-religious-freedom/rate-limits/us-commission-on-international-religious-freedom-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/us-commission-on-international-religious-freedom-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/us-commission-on-international-religious-freedom/finops/us-commission-on-international-religious-freedom-finops.yml
  title: ''
  type: FinOps
  url: finops/us-commission-on-international-religious-freedom-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.uscirf.gov/rss.xml
- group: auth
  href: https://artifacts.apis.io/us-commission-on-international-religious-freedom/security/us-commission-on-international-religious-freedom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-commission-on-international-religious-freedom-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-commission-on-international-religious-freedom
- group: company
  title: ''
  type: Website
  url: https://www.uscirf.gov/
- group: docs
  title: Publications
  type: Documentation
  url: https://www.uscirf.gov/publications
- group: docs
  title: Annual Reports Archive
  type: Documentation
  url: https://www.uscirf.gov/annual-reports
- group: operate
  title: Contact USCIRF
  type: Contact
  url: https://www.uscirf.gov/about-uscirf/contact-us
- group: commercial
  title: Privacy Policy
  type: TermsOfService
  url: https://www.uscirf.gov/privacy-policy
- group: design
  title: USCIRF Vocabulary
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/us-commission-on-international-religious-freedom/refs/heads/main/vocabulary/us-commission-on-international-religious-freedom-vocabulary.yml
- group: design
  title: USCIRF JSON-LD Context
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/us-commission-on-international-religious-freedom/refs/heads/main/json-ld/us-commission-on-international-religious-freedom-context.jsonld
created: '2024-12-25'
description: The US Commission on International Religious Freedom (USCIRF) is an independent, bipartisan federal government commission created by the International Religious Freedom Act (IRFA) of 1998. USCIRF monitors the universal right to freedom of religion or belief abroad, reviews the facts and circumstances of violations of religious freedom internationally, and makes policy recommendations to the President, Secretary of State, and Congress. The Commission publishes an annual report designating Countries of Particular Concern (CPCs) and Special Watch List (SWL) countries, and recommends Entities of Particular Concern (EPCs) among non-state actors.
examples:
- key_count: 10
  name: Uscirf Annual Report Example
  slug: uscirf-annual-report-example
- key_count: 10
  name: Uscirf Country Assessment Example
  slug: uscirf-country-assessment-example
- key_count: 8
  name: Uscirf Policy Recommendation Example
  slug: uscirf-policy-recommendation-example
features:
- description: Comprehensive annual report documenting religious freedom conditions in countries worldwide, with CPC and SWL designations and policy recommendations to the U.S. government.
  name: Annual Report
- description: Formal designation recommendations for countries that engage in or tolerate particularly severe violations of religious freedom, used to guide U.S. foreign policy.
  name: Countries of Particular Concern Designations
- description: Countries that do not meet the CPC threshold but require close monitoring due to severe violations of religious freedom.
  name: Special Watch List
- description: Non-state actor designations for groups that engage in particularly severe violations of religious freedom abroad.
  name: Entities of Particular Concern
- description: Detailed country-by-country assessments of religious freedom conditions, minority group situations, and government treatment of religious communities.
  name: Country Reports and Fact Sheets
- description: Targeted policy recommendations on specific issues, countries, or legislation for the President, Secretary of State, and Congress.
  name: Policy Briefs and Recommendations
finops:
- has_sources: false
  method: generated
  name: US Commission on International Religious Freedom Finops
  primary_unit: request
  service_category: API
  slug: us-commission-on-international-religious-freedom-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/us-commission-on-international-religious-freedom.png
integrations:
- description: USCIRF works with the State Department's Office of International Religious Freedom, and State uses USCIRF recommendations for CPC and SWL designations.
  name: U.S. Department of State
- description: USCIRF reports directly to Congress, submitting annual and special reports with legislative recommendations.
  name: U.S. Congress
json_schemas:
- name: AnnualReport
  property_count: 10
  slug: uscirf-annual-report
- name: CountryAssessment
  property_count: 10
  slug: uscirf-country-assessment
- name: PolicyRecommendation
  property_count: 8
  slug: uscirf-policy-recommendation
json_structures:
- name: Uscirf Annual Report Structure
  property_count: 10
  slug: uscirf-annual-report-structure
- name: Uscirf Country Assessment Structure
  property_count: 10
  slug: uscirf-country-assessment-structure
- name: Uscirf Policy Recommendation Structure
  property_count: 8
  slug: uscirf-policy-recommendation-structure
jsonld:
- class_count: 3
  name: Us Commission On International Religious Freedom Context
  property_count: 25
  slug: us-commission-on-international-religious-freedom-context
layout: provider
modified: '2026-10-06'
name: US Commission on International Religious Freedom
nav: Providers
network: true
overview: 'US Commission on International Religious Freedom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Federal Government, Religious Freedom, International Human Rights, and Foreign Policy.


  The US Commission on International Religious Freedom catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  US Commission on International Religious Freedom''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: US Commission on International Religious Freedom Plans Pricing
  plan_count: 3
  slug: us-commission-on-international-religious-freedom-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: US Commission on International Religious Freedom Rate Limits
  slug: us-commission-on-international-religious-freedom-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: US Commission on International Religious Freedom — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: us-commission-on-international-religious-freedom-jsonschema-spectral-rules
score:
  band: emerging
  composite: 17.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.66
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 27.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-commission-on-international-religious-freedom/us-commission-on-international-religious-freedom-2026-06-20T200619.png
security:
- kind: domain-security
  name: US Commission on International Religious Freedom Domain Security
  slug: us-commission-on-international-religious-freedom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: us-commission-on-international-religious-freedom
tags:
- Federal Government
- Religious Freedom
- International Human Rights
- Foreign Policy
use_cases:
- description: Using USCIRF designations and reports to understand U.S. government positions on international religious freedom and foreign policy priorities.
  name: Foreign Policy Analysis
- description: Assessing religious freedom risks in specific countries using CPC, SWL, and country report data for diplomatic, humanitarian, or business purposes.
  name: Country Risk Assessment
- description: Academic and advocacy research on international religious freedom conditions, trends, and the effectiveness of U.S. policy interventions.
  name: Human Rights Research
- description: Using USCIRF country assessments as supporting documentation for asylum claims and refugee status determinations involving religious persecution.
  name: Refugee and Asylum Applications
- description: Informing legislative advocacy and policy development using USCIRF recommendations and findings on specific countries or religious freedom issues.
  name: Congressional and Policy Advocacy
website: https://www.uscirf.gov/
---
