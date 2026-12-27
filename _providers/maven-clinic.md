---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/maven-clinic/security/maven-clinic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/maven-clinic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/maven-clinic/security/maven-clinic-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maven-clinic-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maven-clinic/security/maven-clinic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maven-clinic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mavenclinic.com/
- group: other
  title: ''
  type: Employers
  url: https://www.mavenclinic.com/for-employers
- group: commercial
  title: ''
  type: HealthPlans
  url: https://www.mavenclinic.com/for-health-plans
- group: other
  title: ''
  type: Consultants
  url: https://www.mavenclinic.com/for-consultants
- group: other
  title: ''
  type: Research
  url: https://www.mavenclinic.com/research
- group: operate
  title: ''
  type: Contact
  url: https://www.mavenclinic.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.mavenclinic.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mavenclinic/
- group: company
  title: ''
  type: Blog
  url: https://www.mavenclinic.com/blog
- group: other
  href: https://artifacts.apis.io/maven-clinic/compliance/maven-clinic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maven-clinic-compliance.yml
created: '2026-05-23'
description: Maven Clinic is a virtual clinic for women's and family health serving 2,300+ employers and 28 million covered lives globally. Programs span fertility and family building, maternity and newborn care, parenting and pediatrics, menopause and midlife health, GLP-1 and hormone care, and a 30+ specialty virtual clinic. Maven sells primarily B2B through employer benefits and health plan partnerships, with go-to-market surfaces for employers, health plans, and benefits consultants. Maven's care model is validated by 40+ peer-reviewed studies and Milliman-audited outcomes. No public developer API has been identified - partner integrations are handled via gated employer and health plan onboarding. This entry catalogs the company surface for the API Evangelist index.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maven-clinic.png
layout: provider
modified: '2026-05-23'
name: Maven Clinic
nav: Providers
network: true
overview: 'Maven Clinic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Femtech, Women''s Health, Family Health, Virtual Care, and Telehealth.


  Maven Clinic''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.5
      facet: regulatory
      mean: 12.1
      score: 15.4
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 9.5
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maven-clinic/maven-clinic-2026-06-20T185045.png
security:
- kind: domain-security
  name: Maven Clinic Domain Security
  slug: maven-clinic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maven Clinic Vulnerability Disclosure
  slug: maven-clinic-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Maven Clinic Trust Center
  slug: maven-clinic-trust-center
  summary_line: SOC 2, HIPAA
slug: maven-clinic
tags:
- Femtech
- Women's Health
- Family Health
- Virtual Care
- Telehealth
- Fertility
- Maternity
- Menopause
- Employer Benefits
- Health Plans
website: https://www.mavenclinic.com/
---
