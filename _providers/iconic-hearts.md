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
  href: https://artifacts.apis.io/iconic-hearts/hosts/iconic-hearts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iconic-hearts-hosts.yml
- group: other
  href: https://artifacts.apis.io/iconic-hearts/vendors/iconic-hearts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iconic-hearts-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iconichearts.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iconichearts.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.iconichearts.com/sendit/team
- group: auth
  href: https://artifacts.apis.io/iconic-hearts/security/iconic-hearts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iconic-hearts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iconichearts.com/
- group: commercial
  href: https://artifacts.apis.io/iconic-hearts/terms/iconic-hearts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iconic-hearts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iconic-hearts/privacy/iconic-hearts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iconic-hearts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iconic-hearts/eligibility/iconic-hearts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iconic-hearts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/iconic-hearts/ai-preferences/iconic-hearts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/iconic-hearts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/iconic-hearts/data-license/iconic-hearts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/iconic-hearts-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.iconichearts.com/
  reason: no-developer-program
  state: none
created: '2026-10-25'
description: Iconic Hearts Inc builds a social platform for Generation Alpha, offering a suite of apps—Sendit, Noteit, Starmatch, Linkit—that enable young users to ask questions, share notes, match interests, and connect through heart‑shaped link chains. Launched in 2018, the service claims over 250 million users worldwide and aims to become the primary destination for all social interactions among Gen Alpha, fostering lifelong friendships through safe, playful digital experiences.
layout: provider
modified: '2026-10-25'
name: Iconic Hearts
nav: Providers
network: true
overview: Iconic Hearts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Platform, Gen Alpha, and Mobile.
random_paper: 1
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.03
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iconic-hearts/iconic-hearts-2026-11-03T133615.png
security:
- kind: domain-security
  name: Iconic Hearts Domain Security
  slug: iconic-hearts-domain-security
  summary_line: TLSv1.3 · DMARC
slug: iconic-hearts
tags:
- Company
- Social
- Platform
- Gen Alpha
- Mobile
website: https://www.iconichearts.com/
---
