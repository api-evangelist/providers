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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/bongo-learn/conformance/bongo-learn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bongo-learn-conformance.yml
- group: other
  href: https://artifacts.apis.io/bongo-learn/hosts/bongo-learn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bongo-learn-hosts.yml
- group: other
  href: https://artifacts.apis.io/bongo-learn/vendors/bongo-learn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bongo-learn-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bongolearn.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://bongolearn.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bongolearn.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://bongolearn.com/tag/news/
- group: other
  title: ''
  type: Leadership
  url: https://bongolearn.com/team/
- group: start
  title: ''
  type: GettingStarted
  url: https://bongolearn.com/channel-sales-onboarding/
- group: auth
  href: https://artifacts.apis.io/bongo-learn/security/bongo-learn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bongo-learn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bongolearn.com
- group: docs
  title: ''
  type: Documentation
  url: https://bongolearn.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://bongolearn.com/blog/
- group: company
  title: ''
  type: About
  url: https://bongolearn.com/about/
- group: company
  title: ''
  type: Careers
  url: https://bongolearn.com/careers-at-bongo/
- group: operate
  title: ''
  type: Contact
  url: https://bongolearn.com/contact
- group: commercial
  href: https://artifacts.apis.io/bongo-learn/terms/bongo-learn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bongo-learn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bongo-learn/privacy/bongo-learn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bongo-learn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bongo-learn/eligibility/bongo-learn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bongo-learn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bongo-learn/ai-preferences/bongo-learn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bongo-learn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bongo-learn/data-license/bongo-learn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bongo-learn-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: The documentation pages return JavaScript challenges preventing automated reading.
  evidence:
  - status: 429
    url: https://bongolearn.com/resources/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-02'
description: Bongo Learn provides an assessment and skills development platform for partners and higher education, offering AI role‑play, video assessments, scoring, and coaching tools to certify and measure partner enablement and student learning outcomes.
image: https://bongolearn.com/wp-content/uploads/2026/03/partner-background.png
layout: provider
modified: '2026-10-02'
name: Bongo Learn
nav: Providers
network: true
overview: 'Bongo Learn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Artificial Intelligence, Assessment, Partner Enablement, and Skills Development.


  Bongo Learn''s developer surface includes getting-started guide, documentation, engineering blog, and 18 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 18.4
      score: 17.3
      weight: 0.15
    base: 19.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.47
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 9.5
  previous_composite: 19.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.3
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bongo-learn/bongo-learn-2026-11-03T122214.png
security:
- kind: domain-security
  name: Bongo Learn Domain Security
  slug: bongo-learn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bongo-learn
tags:
- Education
- Artificial Intelligence
- Assessment
- Partner Enablement
- Skills Development
- Platform
website: https://bongolearn.com
---
