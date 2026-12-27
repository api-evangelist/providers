---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
api_count: 1
apis:
- description: Public API for ICE server configuration and other integration points.
  name: Pop API
  slug: pop-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/pop/well-known/pop-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pop-status-security.txt
- group: agent
  href: https://artifacts.apis.io/pop/llms/pop-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pop-llms.txt
- group: agent
  href: https://artifacts.apis.io/pop/well-known/pop-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pop-well-known.yml
- group: other
  href: https://artifacts.apis.io/pop/hosts/pop-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pop-hosts.yml
- group: other
  href: https://artifacts.apis.io/pop/vendors/pop-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pop-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pop.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.pop.com/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://dev.pop.com/
- group: auth
  href: https://artifacts.apis.io/pop/security/pop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pop.com
- group: commercial
  title: ''
  type: Pricing
  url: https://pop.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.pop.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pop.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pop.com/eula
- group: start
  title: ''
  type: SignUp
  url: https://pop.com/login
- group: commercial
  href: https://artifacts.apis.io/pop/terms/pop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pop/privacy/pop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pop-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/pop/data-license/pop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pop-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: The developer portal at https://dev.pop.com/ is a JavaScript‑rendered SPA, providing no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://dev.pop.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Pop is a remote collaboration platform that provides multiplayer screen sharing, voice and video, whiteboarding, and integrated Slack calls, enabling teams to work together as if in the same room. It supports macOS, Windows, Linux, and major browsers, offering low‑latency screen sharing and the ability for each participant to control the shared screen with their own mouse and keyboard. Pop also offers a public API endpoint for ICE server configuration and provides pricing plans for individuals and teams. The company, Pop Technologies, Inc., markets its product for pair programming, remote meetings, and collaborative brainstorming.
image: https://pop.com/assets/img/unfurl.png
layout: provider
modified: '2026-10-29'
name: Pop
nav: Providers
network: true
overview: 'Pop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Screen Sharing, Video Conferencing, and Whiteboarding.


  Pop''s developer surface includes changelog, documentation, pricing, support, signup flow, and 13 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 15.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.4
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pop/pop-2026-11-03T141405.png
security:
- kind: authentication
  name: Pop Authentication
  slug: pop-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Pop Domain Security
  slug: pop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pop
tags:
- Company
- Collaboration
- Screen Sharing
- Video Conferencing
- Whiteboarding
- Remote Work
website: https://pop.com
---
