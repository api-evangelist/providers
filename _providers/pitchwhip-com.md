---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    event_surface_described: documented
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
  score: 1.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for PitchWhip platform providing prospect data and integration endpoints.
  name: PitchWhip API
  slug: pitchwhip-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pitchwhip-com/plans/pitchwhip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pitchwhip-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://pitchwhip.com/security
- group: agent
  href: https://artifacts.apis.io/pitchwhip-com/llms/pitchwhip-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pitchwhip-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pitchwhip-com/well-known/pitchwhip-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pitchwhip-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pitchwhip-com/well-known/pitchwhip-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pitchwhip-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pitchwhip-com/hosts/pitchwhip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pitchwhip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pitchwhip-com/vendors/pitchwhip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pitchwhip-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://pitchwhip.com/integrations/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pitchwhip.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pitchwhip.com/support
- group: auth
  title: ''
  type: Security
  url: https://pitchwhip.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pitchwhip.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pitchwhip.com/pricing
- group: start
  title: ''
  type: Login
  url: https://pitchwhip.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://pitchwhip.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://pitchwhip.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://pitchwhip.com/ai-assistants
- group: auth
  href: https://artifacts.apis.io/pitchwhip-com/security/pitchwhip-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pitchwhip-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pitchwhip-com/security/pitchwhip-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pitchwhip-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pitchwhip-com/security/pitchwhip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pitchwhip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pitchwhip.com/
coverage:
  checked: '2026-11-21'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://pitchwhip.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PitchWhip provides a platform that helps sales teams find prospects on LinkedIn, offering cold call scripts, direct dial numbers, and contact reveals. Users can check fit before outreach, with free daily scripts and paid plans for higher volume. The service integrates with tools like HubSpot, Salesforce, and Google Sheets, and offers AI assistants to streamline prospecting.
image: https://pitchwhip.com/opengraph-image.png?e31b5a01c6692749
layout: provider
modified: '2026-11-21'
name: PitchWhip
nav: Providers
network: true
overview: 'PitchWhip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cold-Calling, LinkedIn Tools, Direct Dials, Call Scripts, and Follow‑up Emails.


  PitchWhip''s developer surface includes support, pricing, documentation, changelog, getting-started guide, and 16 more developer resources.'
plans:
- name: PitchWhip Plans Pricing
  plan_count: 2
  slug: pitchwhip-com-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 29.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PitchWhip Domain Security
  slug: pitchwhip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PitchWhip Vulnerability Disclosure
  slug: pitchwhip-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PitchWhip Trust Center
  slug: pitchwhip-com-trust-center
  summary_line: GDPR
slug: pitchwhip-com
tags:
- Cold-Calling
- LinkedIn Tools
- Direct Dials
- Call Scripts
- Follow‑up Emails
website: https://pitchwhip.com/
---
