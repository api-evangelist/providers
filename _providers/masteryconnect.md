---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.masteryconnect.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.instructure.com/mastery — a different registrable domain (masteryconnect.com -> instructure.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  type: Blog
  url: https://www.instructure.com/resources/blog
- group: other
  title: Instructure
  type: ParentCompany
  url: https://apis.io/providers/instructure/
- group: auth
  href: https://artifacts.apis.io/masteryconnect/security/masteryconnect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masteryconnect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.masteryconnect.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.instructure.com/k12/products/mastery/mastery-connect
- group: start
  title: ''
  type: Login
  url: https://app.masteryconnect.com/login
- group: start
  title: ''
  type: SignUp
  url: https://www.instructure.com/k12/products/mastery/request-demo
- group: operate
  title: ''
  type: Support
  url: https://www.instructure.com/support/canvas-support-faq
created: '2026-07-17'
description: MasteryConnect is a K-12 formative assessment and standards-mastery platform, now part of Instructure. It helps teachers and districts build standards-aligned assessments (from prebuilt items or custom content), deliver common and benchmark assessments, auto-score results, and turn the data into intuitive mastery reports that guide interventions. It integrates tightly with the Canvas LMS through single sign-on and real-time data synchronization. MasteryConnect was originally surfaced as a portfolio company of Trinity Ventures and added to the API Evangelist network; it was acquired by Instructure in 2019 and does not publish a standalone public developer API — integration is delivered through the Canvas LMS platform and its REST API.
image: https://www.instructure.com/themes/custom/instructure/logo.svg
layout: provider
modified: '2026-10-06'
name: MasteryConnect
nav: Providers
network: true
overview: 'MasteryConnect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Assessment, K-12 Education, and Formative Assessment.


  MasteryConnect''s developer surface includes engineering blog, signup flow, support, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 18.4
      score: 3.3
      weight: 0.15
    base: 8.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.82
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/masteryconnect/masteryconnect-2026-07-25T230348.png
security:
- kind: domain-security
  name: MasteryConnect Domain Security
  slug: masteryconnect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: masteryconnect
tags:
- Company
- EdTech
- Assessment
- K-12 Education
- Formative Assessment
- Standards Mastery
- LMS
- Instructure
website: https://www.masteryconnect.com
---
