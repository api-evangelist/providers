---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GlockApps provides email deliverability testing and reporting via its web platform. Documentation is available at the Help Center.
  name: GlockApps API
  slug: glockapps-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/glockapps-com/plans/glockapps-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glockapps-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://glockapps.com/trust/
- group: auth
  href: https://artifacts.apis.io/glockapps-com/security/glockapps-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/glockapps-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/glockapps-com/llms/glockapps-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glockapps-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/glockapps-com/well-known/glockapps-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glockapps-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/glockapps-com/hosts/glockapps-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glockapps-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/glockapps-com/vendors/glockapps-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glockapps-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.glockapps.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glockapps.com/privacy-policies/
- group: commercial
  title: ''
  type: Pricing
  url: https://glockapps.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://glockapps.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.glockapps.com/art/how-to-setup-ip-reputation-monitor/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.glockapps.com/
- group: auth
  href: https://artifacts.apis.io/glockapps-com/security/glockapps-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glockapps-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glockapps-com/security/glockapps-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/glockapps-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/glockapps-com/security/glockapps-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glockapps-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glockapps.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.glockapps.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: Test email deliverability across global providers with GlockApps. Receive detailed reports with inbox placement, spam score, IP/domain reputation, blocklist check, and content analysis. The platform helps senders improve email performance and ensure messages reach inboxes.
image: https://a-us.storyblok.com/f/1020841/512x512/9ba02f4d93/cropped-favicon.png
layout: provider
modified: '2026-11-10'
name: GlockApps
nav: Providers
network: true
overview: 'GlockApps is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, Deliverability, Software-as-a-Service, Marketing, and Testing.


  GlockApps'' developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: GlockApps Plans Pricing
  plan_count: 2
  slug: glockapps-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 22.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.59
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glockapps-com/glockapps-com-2026-12-08T212535.png
security:
- kind: domain-security
  name: GlockApps Domain Security
  slug: glockapps-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GlockApps Vulnerability Disclosure
  slug: glockapps-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: GlockApps Trust Center
  slug: glockapps-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: glockapps-com
tags:
- Email
- Deliverability
- Software-as-a-Service
- Marketing
- Testing
website: https://glockapps.com/
---
