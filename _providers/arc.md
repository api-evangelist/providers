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
- group: company
  title: ''
  type: Website
  url: https://arc.dev/
- group: commercial
  title: ''
  type: Pricing
  url: https://arc.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://arc.dev/talent-blog
- group: start
  title: ''
  type: SignUp
  url: https://arc.dev/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arc.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arc.dev/privacy
- group: auth
  href: https://artifacts.apis.io/arc/security/arc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/arc/terms/arc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arc/privacy/arc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arc/eligibility/arc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arc/ai-preferences/arc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arc/data-license/arc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arc-data-license.yml
created: '2026-07-17'
description: Arc (arc.dev, formerly CodementorX, and sister to the Codementor mentorship marketplace) is a remote talent marketplace that connects companies with vetted freelance and full-time software developers, designers, marketers, and product managers across 190 countries. Arc screens applicants down to roughly the top 2%, and partners with Deel and Remote for cross-border payroll and compliance. Arc operates as a hiring platform and does not publish a public developer API, OpenAPI specification, SDKs, or webhook surface.
image: https://cdn.arc.dev/arc-next-landing/images/client/og.png
layout: provider
modified: '2026-07-18'
name: Arc
nav: Providers
network: true
overview: 'Arc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Hiring, Talent Marketplace, and Remote Work.


  Arc''s developer surface includes pricing, engineering blog, signup flow, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.84
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arc/arc-2026-07-25T201006.png
security:
- kind: domain-security
  name: Arc Domain Security
  slug: arc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arc
tags:
- Company
- Recruiting
- Hiring
- Talent Marketplace
- Remote Work
- Developers
- Freelance
website: https://arc.dev/
---
