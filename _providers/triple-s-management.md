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
api_count: 2
apis:
- description: Mi Triple-S is the online provider portal for Triple-S Salud, offering healthcare providers access to insured eligibility verification, claims and payments management, re-credentialing, and provider d
  name: Triple-S Salud Provider Portal
  slug: triple-s-salud-provider-portal
- description: Provider resources for Triple-S Advantage, the Medicare Advantage plan operated by Triple-S in Puerto Rico, including eligibility, prior authorizations, and claims management tools.
  name: Triple-S Advantage Provider Information
  slug: triple-s-advantage-provider-portal
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/triple-s-management/plans/triple-s-management-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triple-s-management-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/triple-s-management/rate-limits/triple-s-management-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/triple-s-management-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/triple-s-management/finops/triple-s-management-finops.yml
  title: ''
  type: FinOps
  url: finops/triple-s-management-finops.yml
- group: auth
  href: https://artifacts.apis.io/triple-s-management/security/triple-s-management-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triple-s-management-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/triple-s-management
- group: company
  title: ''
  type: Website
  url: https://www.triple-s-management.com
- group: company
  title: ''
  type: Website
  url: https://management.grupotriples.com/en/
- group: other
  title: ''
  type: Triple-S Salud
  url: https://salud.grupotriples.com/en/
- group: other
  title: ''
  type: Triple-S Advantage
  url: https://advantage.grupotriples.com/en/
- group: other
  title: ''
  type: Triple-S Vida
  url: https://vida.grupotriples.com/en/
- group: start
  title: ''
  type: Provider Portal
  url: https://service.ssspr.com/provider/login.aspx
- group: other
  title: ''
  type: Credentialing Platform
  url: https://www.ocshc.com/
- group: start
  title: ''
  type: Payment Portal
  url: https://ts.assertus.com/auth/login/index/
- group: start
  title: ''
  type: Member Portal
  url: https://salud.grupotriples.com/en/
- group: design
  href: https://artifacts.apis.io/triple-s-management/vocabulary/triple-s-management-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/triple-s-management-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/triple-s-management/json-ld/triple-s-management-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/triple-s-management-context.jsonld
created: '2026-03-24'
description: Triple-S Management Corporation is the largest managed care company in Puerto Rico in terms of membership, providing health, life, and property and casualty insurance. A subsidiary of GuideWell (parent of Florida Blue), Triple-S operates as an independent licensee of the Blue Cross Blue Shield Association for Puerto Rico and the U.S. Virgin Islands. Its subsidiaries include Triple-S Salud (managed care), Triple-S Advantage (Medicare Advantage), Triple-S Vida (life insurance), Triple-S Propiedad (property and casualty), Salus (medical clinics), and CarePoint (IPA).
finops:
- has_sources: false
  method: generated
  name: Triple-S Management Finops
  primary_unit: request
  service_category: API
  slug: triple-s-management-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/triple-s-management.png
json_schemas:
- name: Triple-S Management Health Plan Member
  property_count: 11
  slug: triple-s-management-member
json_structures:
- name: Triple-S Management Member Structure
  property_count: 0
  slug: triple-s-management-member-structure
jsonld:
- class_count: 21
  name: Triple S Management Context
  property_count: 0
  slug: triple-s-management-context
layout: provider
modified: '2026-05-03'
name: Triple-S Management
nav: Providers
network: true
overview: 'Triple-S Management is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Health Insurance, Managed Care, Medicare Advantage, Puerto Rico, and Blue Cross Blue Shield.


  The Triple-S Management catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Triple-S Management Plans Pricing
  plan_count: 3
  slug: triple-s-management-plans-pricing
press:
- date: ''
  title: Revenue for Triple-S Management (GTS)
  url: https://companiesmarketcap.com/triple-s-management/revenue/
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/1171662/000095010321012760/dp156655_8k.htm
- date: ''
  title: GuideWell to Acquire Triple-S Management in ...
  url: https://www.prnewswire.com/news-releases/guidewell-to-acquire-triple-s-management-in-combination-designed-to-drive-health-care-affordability-and-improve-health-outcomes-in-florida-and-puerto-rico-301361460.html
- date: ''
  title: Triple-S, MCS, Liberty announce Puerto Rico hires
  url: https://newsismybusiness.com/triple-s-mcs-liberty-announce-puerto-rico-hires/
- date: ''
  title: Health Insurance Company Seeks Supreme Court Review ...
  url: https://www.taxnotes.com/research/federal/court-documents/court-petitions-and-briefs/health-insurance-company-seeks-supreme-court-review-of-decision-to/wkvm
random_paper: 34
rate_limits:
- limit_count: 5
  name: Triple-S Management Rate Limits
  slug: triple-s-management-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Triple-S Management — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: triple-s-management-jsonschema-spectral-rules
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 16.6
      score: 4.2
      weight: 0.15
    base: 14.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 15
    catalog_earned: 58.8
    catalog_earned_first_party: 0.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 4.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/triple-s-management/triple-s-management-2026-06-20T195730.png
security:
- kind: domain-security
  name: Triple-S Management Domain Security
  slug: triple-s-management-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triple-s-management
tags:
- Health Insurance
- Managed Care
- Medicare Advantage
- Puerto Rico
- Blue Cross Blue Shield
- Healthcare
website: https://www.triple-s-management.com
---
