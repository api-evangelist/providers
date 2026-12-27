---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Humana Agentic Access
  operation_count: 12
  slug: humana-agentic-access
  summary_line: 12 operations
api_count: 7
apis:
- description: FHIR R4-compliant API surface for medication-related resources including Medication, MedicationKnowledge, MedicationRequest, drug formulary List resources, and supporting payer data.
  name: Humana FHIR Medication API
  slug: humana-fhir-medication-api
- description: FHIR R4-compliant API surface for insurance coverage data, including Coverage, ExplanationOfBenefits, and InsurancePlan resources used to satisfy CMS Patient Access and Provider Directory rules.
  name: Humana FHIR Coverage and Benefits API
  slug: humana-fhir-coverage-api
- description: FHIR R4-compliant API surface for provider directory information, including Patient, Practitioner, PractitionerRole, Organization, Location, and DocumentReference resources.
  name: Humana FHIR Provider Directory API
  slug: humana-fhir-provider-directory-api
- baseURL: https://fhir.humana.com/api
  baseurl_source: declared
  description: Clinical FHIR resources
  name: Humana Clinical API
  slug: humana-clinical-api
- baseURL: https://fhir.humana.com/api
  baseurl_source: declared
  description: Coverage and insurance FHIR resources
  name: Humana Coverage API
  slug: humana-coverage-api
- baseURL: https://fhir.humana.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: Patient and provider demographic FHIR resources
  name: Humana Demographic API
  slug: humana-demographic-api
- baseURL: https://fhir.humana.com/api
  baseurl_source: declared
  description: Medication FHIR resources
  name: Humana Medications API
  slug: humana-medications-api
artifact_total: 19
collections:
- collection_type: open
  name: Humana FHIR Clinical API
  slug: open-humana-clinical-api
- collection_type: open
  name: Humana FHIR Clinical Coverage API
  slug: open-humana-coverage-api
- collection_type: open
  name: Humana FHIR Clinical Demographic API
  slug: open-humana-demographic-api
- collection_type: open
  name: Humana FHIR Clinical Medications API
  slug: open-humana-medications-api
- collection_type: open
  name: Humana FHIR API
  slug: open-humana
common:
- group: commercial
  href: https://artifacts.apis.io/humana/plans/humana-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/humana-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/humana/rate-limits/humana-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/humana-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/humana/finops/humana-finops.yml
  title: ''
  type: FinOps
  url: finops/humana-finops.yml
- group: other
  href: https://artifacts.apis.io/humana/capabilities/humana-capability-edges.yml
  title: Humana Business Capability Map
  type: CapabilityMap
  url: capabilities/humana-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/humana/agentic-access/humana-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/humana-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/humana/security/humana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/humana-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/humana/authentication/humana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/humana-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/humana
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/humana
- group: start
  title: ''
  type: Portal
  url: https://developers.humana.com/
- group: company
  title: ''
  type: Website
  url: https://www.humana.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.humana.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.humana.com/legal/terms-conditions
- group: design
  title: ''
  type: Rules
  url: https://raw.githubusercontent.com/api-evangelist/humana/refs/heads/main/humana-rules.yml
- group: other
  href: https://artifacts.apis.io/humana/privacy/humana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/humana-privacy-policy.yml
created: '2025-01-07'
description: Humana is a U.S. health insurance company that provides Medicare, Medicaid, and employer-sponsored health insurance plans, along with wellness programs and healthcare services. Humana publishes a suite of FHIR-compliant APIs that give third-party applications access to member health data, coverage information, drug formularies, and provider directories under CMS interoperability rules.
finops:
- has_sources: true
  method: generated
  name: Humana Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: humana-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/humana.png
layout: provider
modified: '2026-05-19'
name: Humana
nav: Providers
network: true
overview: 'Humana is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Clinical API, Coverage API, Demographic API, and 4 more. Tagged areas include FHIR, Health Insurance, Healthcare, Interoperability, and Medicare.


  The Humana catalog on APIs.io includes 1 Spectral governance ruleset.


  Humana''s developer surface includes authentication, developer portal, and 13 more developer resources.'
plans:
- name: Humana Plans Pricing
  plan_count: 4
  slug: humana-plans-pricing
press:
- date: ''
  title: Humana Redefines the Member Experience with Agent ...
  url: https://news.humana.com/news/articles/humana-redefines-the-member-experience-with-agent-assist-built-with-google-cloud
- date: ''
  title: Humana and Google Expand Partnership to Help Reduce ...
  url: https://www.googlecloudpresscorner.com/2024-07-25-Humana-and-Google-Expand-Partnership-to-Help-Reduce-Cost-of-Care-and-Improve-Member-Experiences
- date: ''
  title: Humana deploys AI support tool for call centers
  url: https://www.healthcaredive.com/news/humana-call-center-ai-agent-assist-google-cloud/811200/
- date: ''
  title: October 9, 2025 VIA EMAIL Mr. Jim Rechtin President and ...
  url: https://www.hsgac.senate.gov/wp-content/uploads/2025-10-09-Letter-from-Ranking-Member-Blumenthal-to-Humana.pdf
- date: ''
  title: Humana Redefines the Member Experience with Agent ...
  url: https://www.prnewswire.com/news-releases/humana-redefines-the-member-experience-with-agent-assist-built-with-google-cloud-302677922.html
random_paper: 34
rate_limits:
- limit_count: 4
  name: Humana Rate Limits
  slug: humana-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Humana API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: humana-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.15
  coverage:
    artifact_dirs: 21
    catalog_earned: 50.5
    catalog_earned_first_party: 0.0
    catalog_gap: 64.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 24.4
    discoverability: 78.6
    operational_transparency: 11.9
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/humana/humana-2026-06-20T182931.png
security:
- kind: authentication
  name: Humana Authentication
  slug: humana-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Humana Domain Security
  slug: humana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: humana
tags:
- FHIR
- Health Insurance
- Healthcare
- Interoperability
- Medicare
- Fortune 100
website: https://www.humana.com/
---
