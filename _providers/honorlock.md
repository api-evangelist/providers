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
api_count: 6
apis:
- description: Generate the integration and user authentication tokens that authorize an assessment platform to provision and drive Honorlock proctoring on behalf of an institution. Endpoints are modeled from Honorl
  name: Honorlock Authentication API
  slug: honorlock-authentication-api
- description: 'Create and list the users (students, instructors, administrators) that participate in proctored exams. Part of the API-driven enablement flow that mirrors what LTI 1.3 provisions automatically inside '
  name: Honorlock Users API
  slug: honorlock-users-api
- description: 'Create and manage the courses that group exams and enrolled users when an assessment platform integrates directly rather than through an LMS. Endpoints are modeled from Honorlock''s public integration '
  name: Honorlock Courses API
  slug: honorlock-courses-api
- description: Create and configure proctored exams - the settings that determine which integrity controls (ID verification, browser guard, recording, room scan, live pop-in, Search and Destroy) apply to an assessme
  name: Honorlock Exams API
  slug: honorlock-exams-api
- description: Drive the exam-taker lifecycle - set up a session, verify that the test taker has completed the authentication steps (Verify Authentication), begin the proctored attempt, and close it out (End Exam Se
  name: Honorlock Exam Sessions API
  slug: honorlock-exam-sessions-api
- description: Browser-side Integration SDK and Elements UI components that embed the Honorlock exam-taker experience into a custom assessment platform - browser extension verification, pre-exam authentication and r
  name: Honorlock Elements & Integration SDK
  slug: honorlock-elements-sdk
artifact_total: 8
common:
- group: company
  title: ''
  type: Blog
  url: https://honorlock.com/blog/
- group: auth
  href: https://artifacts.apis.io/honorlock/security/honorlock-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/honorlock-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/honorlock/security/honorlock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/honorlock-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/honorlock
- group: company
  title: ''
  type: Website
  url: https://honorlock.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.honorlock.com
- group: docs
  title: ''
  type: Documentation
  url: https://honorlock.com/custom-integrations/
- group: docs
  title: ''
  type: Documentation
  url: https://honorlock.com/integrations/
- group: other
  href: https://artifacts.apis.io/honorlock/compliance/honorlock-compliance.yml
  title: ''
  type: Attestations
  url: compliance/honorlock-compliance.yml
created: '2026-07-05'
description: Honorlock is an online exam proctoring and academic integrity platform for higher education and professional certification. Its primary integration path is LTI 1.3, installed natively into LMS platforms - Canvas, Blackboard, Moodle, D2L Brightspace, Open LMS, Docebo, and Intellum - plus publisher platforms such as Pearson, McGraw Hill, and ALEKS via LMS workflows. For assessment platforms that need to embed proctoring outside an LMS, Honorlock offers a partner developer toolkit ("APIs and Elements") documented at docs.honorlock.com - a REST API for provisioning users, courses, exams, authentication tokens, and exam sessions, plus a browser-based Elements/Integration SDK that drives the exam-taker experience (extension verification, session setup, begin/end session). The developer program is sales-gated (contact-sales onboarding); Honorlock does not publish a self-service API key flow, an OpenAPI description, or a public base URL.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/honorlock.png
layout: provider
modified: '2026-10-06'
name: Honorlock
nav: Providers
network: true
overview: 'Honorlock is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Proctoring, Online Proctoring, Academic Integrity, Assessment, and EdTech.


  Honorlock''s developer surface includes engineering blog, documentation, and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.72
      facet: regulatory
      mean: 18.4
      score: 6.9
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.67
  coverage:
    artifact_dirs: 6
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 69.6
    operational_transparency: 0.0
  previous_composite: 9.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/honorlock/honorlock-2026-07-25T221411.png
security:
- kind: domain-security
  name: Honorlock Domain Security
  slug: honorlock-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Honorlock Trust Center
  slug: honorlock-trust-center
  summary_line: SOC 2
slug: honorlock
tags:
- Proctoring
- Online Proctoring
- Academic Integrity
- Assessment
- EdTech
- LTI
- Exams
- Education
website: https://honorlock.com
---
