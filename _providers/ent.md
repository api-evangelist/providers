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
- group: company
  title: ''
  type: Website
  url: https://ent.ai
- group: company
  title: ''
  type: About
  url: https://ent.ai/company
- group: company
  title: ''
  type: Blog
  url: https://ent.ai/blog
- group: operate
  title: ''
  type: Contact
  url: https://ent.ai/contact
- group: operate
  title: ''
  type: Support
  url: https://ent.ai/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ent.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ent.ai/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://ent.ai/legal
- group: company
  title: ''
  type: Careers
  url: https://ent.ai/joinus
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Ent_Security
- group: agent
  href: https://artifacts.apis.io/ent/well-known/ent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ent-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ent/well-known/ent-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ent-security.txt
- group: auth
  title: ''
  type: Security
  url: https://ent.ai/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/ent/security/ent-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ent-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ent/security/ent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ent-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ent/terms/ent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ent/privacy/ent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ent/eligibility/ent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ent-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ent/data-license/ent-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ent-data-license.yml
created: '2026-07-17'
description: Ent is an intent-aware security platform for the enterprise that protects work as it happens. The company reads human, AI agent, and application activity in real time to understand intent and act at the moment of risk, rather than relying on after-the-fact logs and static policies. Ent is an early-stage security company backed by Felicis and surfaced in the API Evangelist network as a portfolio lead; this profile captures its public web, legal, and security-disclosure surface. No public API, developer portal, SDKs, or OpenAPI have been published to date, so API and specification artifacts are not yet applicable.
image: https://ent.ai/images/og-preview.png
layout: provider
modified: '2026-07-19'
name: Ent
nav: Providers
network: true
overview: 'Ent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Enterprise Security, and Intent-Aware Security.


  Ent''s developer surface includes engineering blog, support, legal docs, and 16 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 13.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.71
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ent/ent-2026-07-25T213424.png
security:
- kind: domain-security
  name: Ent Domain Security
  slug: ent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ent Vulnerability Disclosure
  slug: ent-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ent
tags:
- Company
- Security
- Cybersecurity
- Enterprise Security
- Intent-Aware Security
- AI Security
- Real-Time Security
- Insider Risk
website: https://ent.ai
---
