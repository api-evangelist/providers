---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://petsapp.com
- group: auth
  href: https://artifacts.apis.io/petsapp/security/petsapp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/petsapp-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://petsapp.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://petsapp.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://petsapp.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://docs.petsapp.com
- group: start
  title: ''
  type: Login
  url: https://app.petsapp.com
- group: start
  title: ''
  type: SignUp
  url: https://petsapp.com/demo
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/petsapp
- group: commercial
  href: https://artifacts.apis.io/petsapp/terms/petsapp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/petsapp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/petsapp/privacy/petsapp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/petsapp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/petsapp/eligibility/petsapp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/petsapp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/petsapp/data-license/petsapp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/petsapp-data-license.yml
created: '2026-07-17'
description: PetsApp is a veterinary client engagement and practice communication platform used by more than 1,000 veterinary practices worldwide, with millions of pets registered and millions of dollars in payments processed. It gives clinics two-way SMS and in-app messaging, appointment booking, video consultations, digital payments, wellness and health-care plan management, automated reminders, and a lightweight CRM for building client relationships. PetsApp does not publish a public developer portal or open API; API access and documentation are offered privately to technology and PIMS integration partners through its partner program, and its public docs subdomain is a Jira Service Management customer help center rather than API reference documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/petsapp.png
layout: provider
modified: '2026-07-20'
name: Petsapp
nav: Providers
network: true
overview: 'Petsapp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Practice Management, Client Communication, and Appointments.


  Petsapp''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 14.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/petsapp/petsapp-2026-09-02T151119.png
security:
- kind: domain-security
  name: Petsapp Domain Security
  slug: petsapp-domain-security
  summary_line: TLSv1.3 · DMARC
slug: petsapp
tags:
- Company
- Veterinary
- Practice Management
- Client Communication
- Appointments
- Payments
- Messaging
- Software-as-a-Service
- Animal Health
website: https://petsapp.com
---
