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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/abode/conformance/abode-conformance.yml
  title: ''
  type: Conformance
  url: conformance/abode-conformance.yml
- group: agent
  href: https://artifacts.apis.io/abode/llms/abode-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abode-llms.txt
- group: auth
  href: https://artifacts.apis.io/abode/well-known/abode-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/abode-intercom-security.txt
- group: agent
  href: https://artifacts.apis.io/abode/well-known/abode-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/abode-well-known.yml
- group: other
  href: https://artifacts.apis.io/abode/hosts/abode-hosts.yml
  title: ''
  type: Hosts
  url: hosts/abode-hosts.yml
- group: other
  href: https://artifacts.apis.io/abode/vendors/abode-vendors.yml
  title: ''
  type: Vendors
  url: vendors/abode-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.abodehr.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.abodehr.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.abodehr.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.abodehr.com/blog/dell-internships
- group: start
  title: ''
  type: GettingStarted
  url: https://www.abodehr.com/blog/10-early-career-onboarding-mistakes-and-how-to-avoid-them
- group: docs
  title: ''
  type: Documentation
  url: https://dev.abodehr.com/
- group: auth
  href: https://artifacts.apis.io/abode/security/abode-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/abode-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/abode/security/abode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abodehr.com
- group: commercial
  href: https://artifacts.apis.io/abode/terms/abode-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/abode-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/abode/privacy/abode-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/abode-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/abode/eligibility/abode-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/abode-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/abode/ai-preferences/abode-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/abode-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/abode/data-license/abode-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/abode-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://abodehr.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Abode offers an AI‑powered platform that supports the full early‑career talent journey, from attracting students and capturing interest at events to engaging candidates and converting interns into full‑time hires. The platform provides tools for recruiting, program management, mentorship, leadership development, high‑volume new‑hire experiences, and military hiring for enterprises and small businesses.
image: https://cdn.prod.website-files.com/631eca7a60e214c6f64f5faf/631edb5c59ae5a5a380fe9c6_AdobeSocial.jpg
layout: provider
modified: '2026-10-21'
name: Abode
nav: Providers
network: true
overview: 'Abode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Early‑Career Recruiting, Program Management, Mentorship, Leadership Development, and High-Volume Hiring.


  Abode''s developer surface includes engineering blog, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 19.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.75
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/abode/abode-2026-11-03T120143.png
security:
- kind: domain-security
  name: Abode Domain Security
  slug: abode-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Abode Vulnerability Disclosure
  slug: abode-vulnerability-disclosure
  summary_line: no policy recorded
slug: abode
tags:
- Early‑Career Recruiting
- Program Management
- Mentorship
- Leadership Development
- High-Volume Hiring
- Military Hiring
- Analytics
website: https://abodehr.com
---
