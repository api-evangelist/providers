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
  href: https://artifacts.apis.io/bigup/security/bigup-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bigup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bigup/well-known/bigup-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bigup-support-security.txt
- group: agent
  href: https://artifacts.apis.io/bigup/well-known/bigup-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigup-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigup/hosts/bigup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigup-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.bigup.com/terms.html
- group: operate
  title: ''
  type: Support
  url: https://support.bigup.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.bigup.com/privacy.html
- group: start
  title: ''
  type: Login
  url: https://bigup.com/login
- group: auth
  href: https://artifacts.apis.io/bigup/security/bigup-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bigup-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bigup/security/bigup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bigup.com
coverage:
  checked: '2026-12-10'
  detail: Front page returns a JavaScript shell with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://bigup.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: BigUp is a sports platform that enables fans to watch live streams, make predictions, and join creator‑led communities. It offers tools for real‑time interaction, community building, and monetization, positioning itself as a hub for sports enthusiasts to engage with content and each other across multiple devices.
image: https://dxfs43ozdehie.cloudfront.net/og-images/home.png
layout: provider
modified: '2026-12-10'
name: BigUp
nav: Providers
network: true
overview: 'BigUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Live Streaming, Community, and Predictions.


  BigUp''s developer surface includes support and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 13.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.12
  coverage:
    artifact_dirs: 7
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
    discoverability: 58.9
    operational_transparency: 9.5
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BigUp Domain Security
  slug: bigup-domain-security
  summary_line: TLSv1.2 · DMARC
- kind: vulnerability-disclosure
  name: BigUp Vulnerability Disclosure
  slug: bigup-vulnerability-disclosure
  summary_line: no policy recorded
slug: bigup
tags:
- Company
- Sports
- Live Streaming
- Community
- Predictions
website: https://bigup.com
---
