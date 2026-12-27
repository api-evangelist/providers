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
api_count: 1
apis:
- description: API for Beducated platform offering course data and user management.
  name: Beducated API
  slug: beducated-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/beducated/vendors/beducated-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beducated-vendors.yml
- group: design
  href: https://artifacts.apis.io/beducated/conformance/beducated-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beducated-conformance.yml
- group: other
  href: https://artifacts.apis.io/beducated/hosts/beducated-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beducated-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://support.beducated.com/
- group: company
  title: ''
  type: Newsroom
  url: https://beducated.com/press
- group: start
  title: ''
  type: Login
  url: https://my.beducated.com/login/
- group: auth
  href: https://artifacts.apis.io/beducated/security/beducated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beducated-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beducated.com
- group: docs
  title: ''
  type: Documentation
  url: https://beducated.com/about
- group: start
  title: ''
  type: GettingStarted
  url: https://beducated.com/get-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beducated.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://beducated.com/legal/terms
- group: other
  title: ''
  type: Imprint
  url: https://beducated.com/legal/imprint
- group: commercial
  href: https://artifacts.apis.io/beducated/terms/beducated-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beducated-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beducated/privacy/beducated-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beducated-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beducated/eligibility/beducated-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beducated-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beducated/ai-preferences/beducated-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beducated-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beducated/data-license/beducated-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beducated-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Main site redirects to my.beducated.com and provides no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://app.beducated.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Beducated is an online platform offering 150+ courses on sex and relationships, providing safe, inclusive education for adults of all orientations and genders. It aims to improve sexual skills and confidence through expert-led video tutorials and interactive exercises, fostering better intimacy and personal growth.
image: https://beducated.com/social_images/og-default.jpg
layout: provider
modified: '2026-09-27'
name: Beducated
nav: Providers
network: true
overview: 'Beducated is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Sexual Health, E-Learning, Courses, and Adult Education.


  Beducated''s developer surface includes support, documentation, getting-started guide, and 15 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 18.4
      score: 16.5
      weight: 0.15
    base: 21.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.43
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 21.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beducated/beducated-2026-10-11T101725.png
security:
- kind: domain-security
  name: Beducated Domain Security
  slug: beducated-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: beducated
tags:
- Education
- Sexual Health
- E-Learning
- Courses
- Adult Education
website: https://beducated.com
---
