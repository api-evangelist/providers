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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    markdown_negotiation: true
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
    rate_limit_signal: documented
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
artifact_total: 4
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://willowvoice.com/developers
- group: commercial
  href: https://artifacts.apis.io/willowvoice-com/plans/willowvoice-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/willowvoice-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/willowvoice-com/changelog/willowvoice-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/willowvoice-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.willowvoice.com/
- group: auth
  href: https://artifacts.apis.io/willowvoice-com/security/willowvoice-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/willowvoice-com-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/willowvoice-com/llms/willowvoice-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/willowvoice-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/willowvoice-com/well-known/willowvoice-com-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/willowvoice-com-help-security.txt
- group: agent
  href: https://artifacts.apis.io/willowvoice-com/well-known/willowvoice-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/willowvoice-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/willowvoice-com/hosts/willowvoice-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/willowvoice-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/willowvoice-com/integrations/willowvoice-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/willowvoice-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/willowvoice-com/vendors/willowvoice-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/willowvoice-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.willowvoice.com/
- group: auth
  title: ''
  type: Security
  url: https://willowvoice.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://help.willowvoice.com/en/articles/10876111-install-and-setup-willow-voice-mac-windows
- group: docs
  title: ''
  type: Documentation
  url: https://help.willowvoice.com/
- group: auth
  href: https://artifacts.apis.io/willowvoice-com/security/willowvoice-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/willowvoice-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://willowvoice.com/
- group: company
  title: ''
  type: Blog
  url: https://willowvoice.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://willowvoice.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://willowvoice.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.willowvoice.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://willowvoice.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://willowvoice.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://willowvoice.com/download
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.willowvoice.com/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://willowvoice.com/privacy-policy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://willowvoice.com/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: 'Willow publishes no developer docs or contract: its only API is the "usage API" and "Advanced usage dashboards and API" listed on the Enterprise tier behind Contact sales, and api.willowvoice.com serves only a "Looking for our website?" placeholder.'
  evidence:
  - status: 200
    url: https://willowvoice.com/pricing
  - status: 200
    url: https://willowvoice.com/enterprise
  - status: 200
    url: https://api.willowvoice.com/
  - status: 200
    url: https://willowvoice.com/developers
  reason: sales-gate
  state: gated
created: '2026-12-24'
description: Willow (Willow Voice, Y Combinator-backed) makes AI voice dictation software for Mac, Windows, iPhone and Android that turns speech into formatted text in any app, plus Willow Scribe (AI writing from intent) and Willow Notetaker (bot-free meeting notes for Zoom, Google Meet, Microsoft Teams and Slack huddles). It publishes no public developer API; its Enterprise tier lists a usage API and advanced usage dashboards behind a sales conversation, and Notetaker advertises MCP access for AI agents without a published endpoint.
image: https://framerusercontent.com/images/r5T99HtXhaeAwk3RmXFH0R99uBY.png
layout: provider
modified: '2026-12-24'
name: Willow
nav: Providers
network: true
overview: 'Willow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Voice Dictation, Speech-to-Text, Artificial Intelligence, and Productivity.


  Willow''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, signup flow, and 20 more developer resources.'
plans:
- name: Willow Plans Pricing
  plan_count: 4
  slug: willowvoice-com-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Willow Rate Limits
  slug: willowvoice-com-rate-limits
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 32.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 23.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Willow Domain Security
  slug: willowvoice-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Willow Trust Center
  slug: willowvoice-com-trust-center
  summary_line: SOC 2 Type II, SOC 2 Type I, HIPAA
slug: willowvoice-com
tags:
- Company
- Voice Dictation
- Speech-to-Text
- Artificial Intelligence
- Productivity
- Meeting Notes
- Transcription
website: https://willowvoice.com/
---
