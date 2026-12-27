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
- group: auth
  href: https://artifacts.apis.io/marssg/security/marssg-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/marssg-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/marssg/hosts/marssg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marssg-hosts.yml
- group: other
  href: https://artifacts.apis.io/marssg/vendors/marssg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marssg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/marssg/security/marssg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/marssg-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/marssg/security/marssg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marssg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marssg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.marssg.com/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.marssg.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marssg.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marssg.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marssg.com/hire-talent
- group: operate
  title: ''
  type: Support
  url: https://www.marssg.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/marssg/terms/marssg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marssg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marssg/privacy/marssg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marssg-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/marssg/ai-preferences/marssg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/marssg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/marssg/data-license/marssg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marssg-data-license.yml
created: '2026-10-20'
description: MARS Solutions Group provides AI‑driven recruitment, talent acquisition, and workforce solutions. It connects organizations with pre‑screened candidates, offers returnship programs, leadership development, and industry‑specific staffing across healthcare, technology, and more. The platform delivers end‑to‑end talent lifecycle services, from sourcing and hiring to employee development and transition, helping companies scale their workforce efficiently.
image: https://mars-solution3.s3.us-east-2.amazonaws.com/Ekta_-__MARS_HR_Deck.png
layout: provider
modified: '2026-10-20'
name: MARS Solutions Group
nav: Providers
network: true
overview: 'MARS Solutions Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Artificial Intelligence, Talent Solutions, and Staffing.


  MARS Solutions Group''s developer surface includes documentation, engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 16.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/marssg/marssg-2026-11-03T135342.png
security:
- kind: domain-security
  name: MARS Solutions Group Domain Security
  slug: marssg-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MARS Solutions Group Vulnerability Disclosure
  slug: marssg-vulnerability-disclosure
  summary_line: no policy recorded
slug: marssg
tags:
- Company
- Recruiting
- Artificial Intelligence
- Talent Solutions
- Staffing
website: https://marssg.com/
---
