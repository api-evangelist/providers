---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.7
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: List the studies available to your account and read their configuration - domains, enabled features, reason-for-data-change options, and the reference data a study is built from (sites, roles, groups,
  name: Medrio Studies API
  slug: medrio-studies-api
- description: Create, list, and update clinical trial subjects within a study; manage Medrio and study subject identifiers (including their ePRO variants), activate or deactivate subjects, and list deleted subjects
  name: Medrio Subjects API
  slug: medrio-subjects-api
- description: Read and write electronic case report form (eCRF) data - list a subject's visits, create subject visits from a template, submit and update data entry at the study or form/visit level, and clear a form
  name: Medrio Data Entry API
  slug: medrio-data-entry-api
- description: Administer the account user profile and per-study memberships - read and update your user, change password, list study users, add users to a study, assign or remove roles and site access, and remove a
  name: Medrio Users and Memberships API
  slug: medrio-users-memberships-api
- description: Configure event subscriptions for a study - read the available events configuration, then create, list, update, and delete subscriptions so downstream systems are notified of study events. The push/no
  name: Medrio Subscriptions API
  slug: medrio-subscriptions-api
- description: The V2 REST API behind Medrio's mSource eCOA/ePRO applications (mPRO and mCapture) - read study configuration, files, and users; read and write subject, form, and approval data with an asynchronous ke
  name: Medrio mSource API
  slug: medrio-msource-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Blog
  url: https://medrio.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://medrio.com/feed/
- group: auth
  href: https://artifacts.apis.io/medrio/security/medrio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medrio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medrio.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/medrio
- group: docs
  title: ''
  type: Documentation
  url: https://community.medrio.com/documentation/home
- group: docs
  title: ''
  type: APIReference
  url: https://connectapi.medrio.com/swagger/index.html
- group: docs
  title: ''
  type: OpenAPI
  url: https://connectapi.medrio.com/swagger/v1/swagger.json
- group: start
  title: ''
  type: SignUp
  url: https://medrio.com/contact/
- group: commercial
  href: https://artifacts.apis.io/medrio/plans/medrio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medrio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/medrio/rate-limits/medrio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/medrio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/medrio/finops/medrio-finops.yml
  title: ''
  type: FinOps
  url: finops/medrio-finops.yml
created: '2026-07-05'
description: Medrio is an eClinical / electronic data capture (EDC) platform built for small and scaling life sciences teams, spanning EDC, ePRO/eCOA, eConsent, and RTSM for clinical trials across pharma, biotech, medtech, and diagnostics. Medrio exposes documented REST APIs for integration and data exchange. Medrio API Connect (connectapi.medrio.com) covers study configuration, subject enrollment and identifiers, eCRF form data entry, user and membership administration, reference data (sites, roles, groups, subject statuses), and event subscriptions; it ships a live OpenAPI 3.0 description and Swagger UI. The mSource API (esource.medrio.com) backs the mPRO and mCapture eCOA/ePRO applications for subject-, form-, and approval-level source data capture, including offline access. Both surfaces are request/response REST over HTTPS secured with OAuth 2.0; actual use is gated to Medrio customers with study credentials, and commercial pricing is per-study / contact-sales.
finops:
- has_sources: true
  method: generated
  name: Medrio Finops
  primary_unit: ''
  service_category: eClinical and Electronic Data Capture
  slug: medrio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medrio.png
layout: provider
modified: '2026-10-06'
name: Medrio
nav: Providers
network: true
overview: 'Medrio is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Studies API, Subjects API, Data Entry API, and 3 more. Tagged areas include Clinical Trials, Electronic Data Capture, EDC, E Clinical, and ePRO.


  Medrio''s developer surface includes engineering blog, documentation, API reference, signup flow, and 8 more developer resources.'
plans:
- name: Medrio Plans Pricing
  plan_count: 1
  slug: medrio-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Medrio Rate Limits
  slug: medrio-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 20.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 28.6
    developer_ergonomics: 18.6
    discoverability: 78.6
    operational_transparency: 7.1
  previous_composite: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medrio/medrio-2026-08-07T172404.png
security:
- kind: domain-security
  name: Medrio Domain Security
  slug: medrio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: medrio
tags:
- Clinical Trials
- Electronic Data Capture
- EDC
- E Clinical
- ePRO
- eCOA
- Clinical Data
- Life Sciences
- Healthcare
website: https://medrio.com
---
