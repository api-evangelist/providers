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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: CVS Health does not publish a unified public REST API or developer portal. Pharmacy, PBM, and Aetna integrations are conducted via contracted partner channels using industry-standard rails such as NCP
  name: CVS Health Partner Integrations
  slug: partner-integrations
- baseURL: https://sit1-api-mtls.cvshealth.com
  baseurl_source: declared
  description: CVS Health API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: CVS Health API
  slug: cvs-health-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/cvs-health/rules/cvs-health-rules.yml
  title: ''
  type: Spectral
  url: rules/cvs-health-rules.yml
- group: design
  href: https://artifacts.apis.io/cvs-health/vocabulary/cvs-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cvs-health-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/cvs-health/changelog/cvs-health-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cvs-health-changelog.yml
- group: design
  href: https://artifacts.apis.io/cvs-health/conformance/cvs-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cvs-health-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cvshealth.com/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cvshealth.com/privacy-center.html
- group: agent
  href: https://artifacts.apis.io/cvs-health/llms/cvs-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cvs-health-llms.txt
- group: other
  href: https://artifacts.apis.io/cvs-health/hosts/cvs-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cvs-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/cvs-health/integrations/cvs-health-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cvs-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cvs-health/vendors/cvs-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cvs-health-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.cvshealth.com/about/leadership/prem-shah.html
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cvshealth.com/
- group: commercial
  href: https://artifacts.apis.io/cvs-health/plans/cvs-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cvs-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cvs-health/rate-limits/cvs-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cvs-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cvs-health/finops/cvs-health-finops.yml
  title: ''
  type: FinOps
  url: finops/cvs-health-finops.yml
- group: auth
  href: https://artifacts.apis.io/cvs-health/security/cvs-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cvs-health-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cvs-health
- group: company
  title: ''
  type: Website
  url: https://www.cvshealth.com/
- group: company
  title: ''
  type: AboutUs
  url: https://www.cvshealth.com/about
- group: other
  title: ''
  type: CVSPharmacy
  url: https://www.cvs.com/
- group: other
  title: ''
  type: Caremark
  url: https://www.caremark.com/
- group: other
  title: ''
  type: Aetna
  url: https://www.aetna.com/
- group: build
  title: ''
  type: MinuteClinic
  url: https://www.cvs.com/minuteclinic/
- group: other
  title: ''
  type: OakStreetHealth
  url: https://www.oakstreethealth.com/
- group: other
  title: ''
  type: SignifyHealth
  url: https://www.signifyhealth.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cvshealth.com/news
- group: company
  title: ''
  type: Careers
  url: https://jobs.cvshealth.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cvs-health/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CVSHealth
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cvs-health/cua-agent-kit
coverage:
  checked: '2026-12-08'
  detail: CVS Health does not publish a public developer portal or REST API; integrations are via private partner agreements.
  evidence:
  - status: 200
    url: https://www.cvshealth.com
  reason: not-a-software-company
  state: none
created: '2026-03-21'
description: CVS Health is a Fortune 50 healthcare services and retail pharmacy company. Its core operating units include CVS Pharmacy (retail pharmacy and mail-order), CVS Caremark (pharmacy benefit management / PBM), Aetna (health insurance, Medicare, Medicaid, dental and vision), MinuteClinic (walk-in clinics), Oak Street Health (primary care for Medicare patients), and Signify Health (in-home health evaluations). CVS Health does not currently operate a public developer portal or generally available REST API. Programmatic integrations with CVS Pharmacy, Caremark, and Aetna are typically established through business partnership agreements, EDI / NCPDP pharmacy networks, and HIPAA-aligned interoperability channels (e.g., FHIR endpoints exposed to qualifying healthcare partners under regulatory mandates such as the CMS Interoperability Rule). Developer-facing artifacts in this index are limited to public marketing, corporate, and digital health references.
finops:
- has_sources: true
  method: generated
  name: CVS Health Finops
  primary_unit: ''
  service_category: Healthcare
  slug: cvs-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cvs-health.png
layout: provider
modified: '2026-04-28'
name: CVS Health
nav: Providers
network: true
overview: 'CVS Health is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Aetna, Caremark, CVS Pharmacy, Digital Health, and FHIR.


  The CVS Health catalog on APIs.io includes 1 Spectral governance ruleset.


  CVS Health''s developer surface includes changelog, documentation, and 28 more developer resources.'
plans:
- name: CVS Health Plans Pricing
  plan_count: 2
  slug: cvs-health-plans-pricing
press:
- date: ''
  title: CVS Health News and Press Releases
  url: https://www.prnewswire.com/news/cvs-health/
- date: ''
  title: CVS Health and Google have partnered to use artificial ...
  url: https://www.facebook.com/forbes/posts/cvs-health-and-google-have-partnered-to-use-artificial-intelligence-and-related-/1299449658711688/
- date: ''
  title: CVS Health and Google Cloud announce new strategic ...
  url: https://www.cvshealth.com/news/company-news/cvs-health-and-google-cloud-announce-new-strategic-partnership.html
- date: ''
  title: Improving health plan member experiences with AI
  url: https://www.cvshealth.com/news/innovation/improving-health-plan-member-experiences-with-ai.html
- date: ''
  title: Aetna Launches New AI and Digital Tools to Improve ...
  url: https://www.cvshealth.com/news/innovation/aetna-launches-new-ai-and-digital-tools-to-improve-access-and-care.html
random_paper: 7
rate_limits:
- limit_count: 2
  name: CVS Health Rate Limits
  slug: cvs-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: CVS Health API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: cvs-health-rules
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 19.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.02
  coverage:
    artifact_dirs: 23
    catalog_earned: 41.8
    catalog_earned_first_party: 0.0
    catalog_gap: 73.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 15.6
    discoverability: 67.9
    operational_transparency: 23.8
  previous_composite: 19.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cvs-health/cvs-health-2026-06-20T175405.png
security:
- kind: domain-security
  name: CVS Health Domain Security
  slug: cvs-health-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: cvs-health
tags:
- Aetna
- Caremark
- CVS Pharmacy
- Digital Health
- FHIR
- Health Insurance
- Healthcare
- HIPAA
- Interoperability
- Medicare
- Minute Clinic
- Oak Street Health
- Pharmacy
- Pharmacy Benefits Management
- Prescriptions
- Retail Pharmacy
- Signify Health
- Fortune 100
website: https://www.cvshealth.com/
---
