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
  url: https://lina.co/
- group: company
  title: ''
  type: About
  url: https://lina.co/about
- group: company
  title: ''
  type: Blog
  url: https://lina.co/blog
- group: operate
  title: ''
  type: Support
  url: https://lina.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lina.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lina.co/privacy
- group: company
  title: ''
  type: Press
  url: https://lina.co/press-new
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/joinlina
- group: company
  title: ''
  type: Facebook
  url: https://facebook.com/lina.space
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/join.lina
- group: auth
  href: https://artifacts.apis.io/lina/security/lina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lina-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lina/well-known/lina-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lina-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lina/llms/lina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lina-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lina/terms/lina-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lina-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lina/privacy/lina-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lina-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lina/eligibility/lina-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lina-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lina/ai-preferences/lina-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lina-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lina/data-license/lina-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lina-data-license.yml
created: '2026-07-17'
description: Lina is a medical coworking company providing space, community, and support for independent healthcare practitioners in private practice. Founded by Vicrum Puri and Rachel Puri, Lina offers turnkey private office suites alongside on-demand medical, therapy, and bodywork spaces that are HIPAA and OSHA compliant and bookable by the hour or by the day. Locations operate in NoMad and Grand Central in New York City and Aventura, Florida, with expansion announced for Washington DC, West Palm Beach, the Upper West Side, and Brooklyn. Lina is a Bloomberg Beta portfolio company. It operates a Webflow marketing site and publishes no public API, developer portal, or machine-readable interface as of this enrichment pass.
image: https://cdn.prod.website-files.com/5da74f01c975e728997f59b1/5da798939d56fd798477cdf4_Hero1-p-1600.jpeg
layout: provider
modified: '2026-07-19'
name: Lina
nav: Providers
network: true
overview: 'Lina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Co-Working, Real Estate, and Medical.


  Lina''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lina/lina-2026-07-25T225217.png
security:
- kind: domain-security
  name: Lina Domain Security
  slug: lina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lina
tags:
- Company
- Healthcare
- Co-Working
- Real Estate
- Medical
- Mental Health
- Wellness
- Private Practice
website: https://lina.co/
---
