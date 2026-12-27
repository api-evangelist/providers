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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/campuswire/hosts/campuswire-hosts.yml
  title: ''
  type: Hosts
  url: hosts/campuswire-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://campuswire.com/signin
- group: docs
  title: ''
  type: Documentation
  url: https://dev.campuswire.com/
- group: auth
  href: https://artifacts.apis.io/campuswire/security/campuswire-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/campuswire-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://campuswire.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://campuswire.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://campuswire.com/terms
- group: company
  title: ''
  type: Blog
  url: https://medium.com/campuswire
- group: company
  title: ''
  type: About
  url: https://campuswire.com/about
- group: commercial
  href: https://artifacts.apis.io/campuswire/terms/campuswire-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/campuswire-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/campuswire/privacy/campuswire-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/campuswire-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/campuswire/eligibility/campuswire-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/campuswire-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/campuswire/ai-preferences/campuswire-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/campuswire-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/campuswire/data-license/campuswire-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/campuswire-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: No public developer documentation or API specification was found on campuswire.com or its API subdomains.
  evidence:
  - status: 404
    url: https://api.campuswire.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-06'
description: Campuswire provides an online platform that facilitates class communication, Q&A, chatrooms, and live video for higher education. It aims to improve teaching and learning by offering a modern forum, real‑time discussions, and integrated tools for professors and students, all free to use. The service supports course announcements, discussions, and collaborative learning experiences, positioning itself as a comprehensive alternative to traditional LMS forums.
image: https://static.campuswire.com/images/social-banner.png
layout: provider
modified: '2026-10-06'
name: Campuswire
nav: Providers
network: true
overview: 'Campuswire is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Collaboration, Platform, LMS, and Communications.


  Campuswire''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 18.4
      score: 10.7
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Campuswire Domain Security
  slug: campuswire-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: campuswire
tags:
- Education
- Collaboration
- Platform
- LMS
- Communications
website: https://campuswire.com
---
