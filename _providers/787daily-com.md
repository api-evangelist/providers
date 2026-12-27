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
  href: https://artifacts.apis.io/787daily-com/security/787daily-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/787daily-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/787daily-com/llms/787daily-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/787daily-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/787daily-com/well-known/787daily-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/787daily-com-security.txt
- group: agent
  href: https://artifacts.apis.io/787daily-com/well-known/787daily-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/787daily-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/787daily-com/hosts/787daily-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/787daily-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/787daily-com/vendors/787daily-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/787daily-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://787daily.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://787daily.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://787daily.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://787daily.com/news/
- group: auth
  href: https://artifacts.apis.io/787daily-com/security/787daily-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/787daily-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/787daily-com/security/787daily-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/787daily-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://787daily.com/
- group: commercial
  href: https://artifacts.apis.io/787daily-com/terms/787daily-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/787daily-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/787daily-com/privacy/787daily-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/787daily-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/787daily-com/data-license/787daily-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/787daily-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: No API contract or documentation found; the site provides news content only.
  evidence:
  - status: 404
    url: https://787daily.com/api
  reason: not-a-software-company
  state: none
created: '2026-10-31'
description: 787daily provides English-language news, guides, and real-time alerts about Puerto Rico, covering power outages, water rationing, weather, and local conditions. The site offers live updates, detailed town-by-town information, and resources for residents and visitors, aiming to keep the community informed and safe.
image: https://787daily.com/og-pinned.jpg
layout: provider
modified: '2026-10-31'
name: 787daily
nav: Providers
network: true
overview: '787daily is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include News, Puerto Rico, Alerts, Guides, and Community.


  787daily''s developer surface includes support and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.69
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/787daily-com/787daily-com-2026-12-08T090720.png
security:
- kind: domain-security
  name: 787daily Domain Security
  slug: 787daily-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 787daily Vulnerability Disclosure
  slug: 787daily-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: 787daily-com
tags:
- News
- Puerto Rico
- Alerts
- Guides
- Community
website: https://787daily.com/
---
