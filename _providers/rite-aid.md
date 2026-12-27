---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: 'Rite Aid supports Electronic Data Interchange (EDI) for vendor integration using ANSI/ASC X12 standards (versions 4010 and 5010). Supported transactions include purchase orders (850), invoices (810), '
  name: Rite Aid EDI Integration
  slug: edi-integration
- description: Rite Aid's digital health platform includes an AI health assistant for informational health queries, pharmacy services with prescription transfer and records management, vaccination record access, and
  name: Rite Aid Digital Health Services
  slug: digital-health
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/rite-aid/plans/rite-aid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rite-aid-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rite-aid/rate-limits/rite-aid-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rite-aid-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rite-aid/finops/rite-aid-finops.yml
  title: ''
  type: FinOps
  url: finops/rite-aid-finops.yml
- group: auth
  href: https://artifacts.apis.io/rite-aid/security/rite-aid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rite-aid-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Rite-Aid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/riteaid
- group: company
  title: ''
  type: Website
  url: https://www.rite-aid.com
- group: start
  title: ''
  type: EDIPortal
  url: https://raportal.riteaid.com/
- group: other
  title: ''
  type: EDIServices
  url: https://www.riteaidediservices.com/
- group: other
  title: ''
  type: MobileApp
  url: https://riteaid.com/app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riteaid.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riteaid.com/terms-of-use
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/rite-aid/refs/heads/main/json-schema/rite-aid-edi-transaction-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/rite-aid/refs/heads/main/json-ld/rite-aid-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/rite-aid/refs/heads/main/vocabulary/rite-aid-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://rite-aid.com/llms.txt
created: '2026-03-24'
description: Rite Aid is one of the nation's leading drugstore chains, providing prescription drugs, health and beauty aids, and convenience items. Rite Aid supports vendor integrations through EDI (Electronic Data Interchange) and B2B services, and offers digital health tools including an AI health assistant, pharmacy services, vaccination record management, and preventive health screening programs.
finops:
- has_sources: true
  method: generated
  name: Rite Aid Finops
  primary_unit: ''
  service_category: Retail / Pharmacy
  slug: rite-aid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rite-aid.png
json_schemas:
- name: Rite Aid EDI Transaction
  property_count: 9
  slug: rite-aid-edi-transaction
json_structures:
- name: Rite Aid Edi Transaction Structure
  property_count: 0
  slug: rite-aid-edi-transaction-structure
jsonld:
- class_count: 34
  name: Rite Aid Context
  property_count: 0
  slug: rite-aid-context
layout: provider
modified: '2026-05-02'
name: Rite Aid
nav: Providers
network: true
overview: 'Rite Aid is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include EDI, Fortune 500, Health, Pharmacy, and Prescriptions.


  The Rite Aid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
plans:
- name: Rite Aid Plans Pricing
  plan_count: 1
  slug: rite-aid-plans-pricing
press:
- date: ''
  title: Leveraging Artificial Intelligence to Transform US Retail ...
  url: https://gprjournals.org/journals/index.php/ajt/article/view/456
- date: ''
  title: Rite Aid to face five-year facial recognition technology ban
  url: https://www.youtube.com/watch?v=k4hkQrkVMZQ
- date: ''
  title: The FTC's Case Against Rite Aid's Deployment of AI-Based ...
  url: https://www.arnoldporter.com/en/perspectives/advisories/2024/01/ftc-case-against-rite-aid-deployment-of-ai-based-technology
- date: ''
  title: Rite Aid and Google Cloud Partner to Modernize Pharmacy ...
  url: https://www.prnewswire.com/news-releases/rite-aid-and-google-cloud-partner-to-modernize-pharmacy-operations-and-enhance-the-online-customer-experience-301645616.html
- date: ''
  title: Rite Aid Banned from Using AI Facial Recognition After ...
  url: https://www.ftc.gov/news-events/news/press-releases/2023/12/rite-aid-banned-using-ai-facial-recognition-after-ftc-says-retailer-deployed-technology-without
random_paper: 23
rate_limits:
- limit_count: 1
  name: Rite Aid Rate Limits
  slug: rite-aid-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Rite Aid — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rite-aid-jsonschema-spectral-rules
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 12.1
      score: 4.6
      weight: 0.15
    base: 15.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 12.7
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rite-aid/rite-aid-2026-06-20T193130.png
security:
- kind: domain-security
  name: Rite Aid Domain Security
  slug: rite-aid-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rite-aid
tags:
- EDI
- Fortune 500
- Health
- Pharmacy
- Prescriptions
- Retail
website: https://www.rite-aid.com
---
