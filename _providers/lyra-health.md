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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lyra-health/security/lyra-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lyra-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lyra-health/security/lyra-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyra-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lyrahealth.com
- group: company
  title: ''
  type: About
  url: https://www.lyrahealth.com/about/
- group: other
  title: ''
  type: Leadership
  url: https://www.lyrahealth.com/about/leadership/
- group: other
  title: ''
  type: Solutions
  url: https://www.lyrahealth.com/solutions/
- group: other
  title: ''
  type: ForEmployers
  url: https://www.lyrahealth.com/for-employers/
- group: commercial
  title: ''
  type: ForHealthPlans
  url: https://www.lyrahealth.com/for-health-plans/
- group: other
  title: ''
  type: LyraEmpower
  url: https://www.lyrahealth.com/lyra-empower/
- group: other
  title: ''
  type: LyraApp
  url: https://www.lyrahealth.com/lyra-app/
- group: build
  title: ''
  type: ClinicalResearch
  url: https://www.lyrahealth.com/research/
- group: auth
  title: ''
  type: Security
  url: https://www.lyrahealth.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lyrahealth.com/news/
- group: company
  title: ''
  type: Blog
  url: https://www.lyrahealth.com/blog/
- group: company
  title: ''
  type: Careers
  url: https://careers.lyrahealth.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.lyrahealth.com/contact/
- group: start
  title: ''
  type: MemberLogin
  url: https://care.lyrahealth.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lyrahealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lyra-health
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lyrahealth
- group: other
  href: https://artifacts.apis.io/lyra-health/compliance/lyra-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lyra-health-compliance.yml
created: '2026-05-25'
description: Lyra Health is a Burlingame, California enterprise mental health benefits company founded in 2015 that provides employer-sponsored behavioral health care to more than 20 million members across a network of 30,000+ providers in over 200 countries and territories. The platform combines preventive self-care resources, coaching, evidence-based therapy, medication management, family and pediatric services, and specialized acute care delivered through a benefits-administration model sold to large employers and health plans rather than directly to consumers. Lyra's product surface includes the Lyra App for members, the Lyra Empower AI-powered care platform launched in 2025, Centers of Excellence for pediatric mental health and neurodiversity, a manager coaching program, and a clinical-grade AI guide. Customers include Salesforce, Lululemon, Morgan Stanley, Genentech, Starbucks, JE Dunn, VCA, and the School District of Philadelphia, and in March 2026 the company became Workday Wellness's
  preferred mental health partner. Lyra acquired pediatric and family mental health provider Bend Health in July 2025. Lyra is led by CEO Jennifer Schulz, with Jenny Gonsalves as Chief Product & Technology Officer, Alethea Varra as Chief Clinical Officer, and co-founder Bob Kocher, MD on the board. The company's revenue model is per-member-per- month employer contracts plus utilization-based clinical billing; Lyra does not publish a public developer portal, OpenAPI specification, SDK, CLI, or self-service API, and its only public GitHub repository is an internal fork of an unrelated infrastructure module. All employer, member, HRIS/eligibility, SSO, and EHR integrations are negotiated and delivered through the Lyra customer success and implementation teams rather than through a self-serve developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lyra-health.png
layout: provider
modified: '2026-05-25'
name: Lyra Health
nav: Providers
network: true
overview: 'Lyra Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mental Health, Behavioral Health, Employee Benefits, Enterprise Benefits, and Workforce Wellness.


  Lyra Health''s developer surface includes engineering blog, GitHub presence, and 19 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 12.1
      score: 10.3
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.35
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 14.3
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyra-health/lyra-health-2026-06-20T184811.png
security:
- kind: domain-security
  name: Lyra Health Domain Security
  slug: lyra-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lyra Health Trust Center
  slug: lyra-health-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: lyra-health
tags:
- Mental Health
- Behavioral Health
- Employee Benefits
- Enterprise Benefits
- Workforce Wellness
- Employee Assistance Program
- Therapy
- Coaching
- Medication Management
- Pediatric Mental Health
- Family Care
- Telehealth
- Healthcare
- Health Plans
- Artificial Intelligence
- Lyra Empower
- Lyra App
- Centers of Excellence
website: https://www.lyrahealth.com
---
