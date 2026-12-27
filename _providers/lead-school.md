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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lead School provides educational platform APIs (details not publicly documented).
  name: Lead School API
  slug: lead-school-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/lead-school/llms/lead-school-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lead-school-llms.txt
- group: other
  href: https://artifacts.apis.io/lead-school/hosts/lead-school-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lead-school-hosts.yml
- group: other
  href: https://artifacts.apis.io/lead-school/vendors/lead-school-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lead-school-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://leadschool.in/media/
- group: auth
  href: https://artifacts.apis.io/lead-school/security/lead-school-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lead-school-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lead-school/security/lead-school-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lead-school-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leadschool.in
created: '2026-12-05'
description: Lead School provides an integrated digital learning system for schools that includes curriculum, pedagogy, and technology. It offers solutions such as school ERP software, class and student management systems, digital classrooms, and teacher training programs. The offerings target schools, teachers, and parents in India.
layout: provider
modified: '2026-12-05'
name: Lead School
nav: Providers
network: true
overview: Lead School is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education Technology, School ERP, LMS, Digital Classroom, and Teacher Training.
random_paper: 19
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 18.4
      score: 13.3
      weight: 0.15
    base: 7.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.72
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lead-school/lead-school-2026-12-08T224123.png
security:
- kind: domain-security
  name: Lead School Domain Security
  slug: lead-school-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Lead School Vulnerability Disclosure
  slug: lead-school-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lead-school
tags:
- Education Technology
- School ERP
- LMS
- Digital Classroom
- Teacher Training
- Curriculum
website: https://leadschool.in
---
