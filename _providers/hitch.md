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
    agent_skills: verified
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
  score: 4.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/hitch/hosts/hitch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hitch-hosts.yml
- group: other
  href: https://artifacts.apis.io/hitch/vendors/hitch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hitch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hitch.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.hitch.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hitch.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.hitch.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://help.hitch.com/
- group: auth
  href: https://artifacts.apis.io/hitch/security/hitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hitch.com
- group: commercial
  href: https://artifacts.apis.io/hitch/terms/hitch-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hitch-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hitch/privacy/hitch-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hitch-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hitch/eligibility/hitch-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hitch-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hitch/ai-preferences/hitch-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hitch-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hitch/data-license/hitch-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hitch-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hitch.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hitch.com/.well-known/agent-skills/index.json
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.hitch.com
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Hitch is a city‑to‑city ridesharing platform that connects drivers and passengers for long‑distance trips across the United States. Offering both private and shared rides, Hitch provides door‑to‑door service, transparent pricing starting at $15, and a mobile app on iOS and Android. With over a million seats sold and a 4.3‑star rating, the company emphasizes safety through driver background checks and vehicle standards. It serves multiple states including Texas, Florida, and Oklahoma, and aims to simplify intercity travel for users seeking affordable, reliable transportation.
image: https://www.hitch.com/social_share.png
layout: provider
modified: '2026-10-12'
name: Hitch
nav: Providers
network: true
overview: 'Hitch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ride Hailing, Transportation, Mobile App, and Long Distance.


  Hitch''s developer surface includes support, documentation, and 14 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.14
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 20.2
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/hitch/hitch-2026-11-03T133413.png
security:
- kind: domain-security
  name: Hitch Domain Security
  slug: hitch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hitch
tags:
- Company
- Ride Hailing
- Transportation
- Mobile App
- Long Distance
website: https://www.hitch.com
---
