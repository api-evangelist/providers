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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/spike/plans/spike-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spike-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.spikenow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.spikenow.com/help/
- group: operate
  title: ''
  type: Support
  url: https://www.spikenow.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.spikenow.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.spikenow.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spikenow.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spikenow.com/terms-and-conditions/
- group: auth
  title: ''
  type: Security
  url: https://www.spikenow.com/security/
- group: auth
  href: https://artifacts.apis.io/spike/security/spike-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spike-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spike/security/spike-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spike-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/spike/terms/spike-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spike-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spike/privacy/spike-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spike-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spike/eligibility/spike-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spike-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/spike/data-license/spike-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spike-data-license.yml
created: '2026-07-17'
description: Spike is an AI-powered email and team collaboration platform that turns standard email accounts (Gmail, Outlook, IMAP) into a chat-like, conversational experience. Its consumer Email App reformats existing inboxes into threaded conversations, while Spike Teamspace is an end-to-end email and team-chat service with shared inboxes, channels, groups, collaborative docs, tasks, notes, and built-in video meetings. Spike layers AI features across the inbox for smart prioritization, thread summaries, and draft assistance. The company is a portfolio company of Insight Partners. As of this enrichment pass Spike ships consumer and team applications but publishes no public developer API, OpenAPI specification, or developer portal; the profile below captures its real product, security posture, and public link surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spike.png
layout: provider
modified: '2026-07-21'
name: Spike
nav: Providers
network: true
overview: 'Spike is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, Collaboration, Team Chat, and Productivity.


  Spike''s developer surface includes documentation, support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Spike Plans Pricing
  plan_count: 7
  slug: spike-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 22.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 22.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spike/spike-2026-09-02T160432.png
security:
- kind: domain-security
  name: Spike Domain Security
  slug: spike-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Spike Vulnerability Disclosure
  slug: spike-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: spike
tags:
- Company
- Email
- Collaboration
- Team Chat
- Productivity
- Communications
- Artificial Intelligence
website: https://www.spikenow.com/
---
