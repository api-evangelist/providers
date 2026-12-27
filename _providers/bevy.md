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
artifact_total: 3
common:
- group: company
  title: ''
  type: Blog
  url: https://bevy.com/b/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://bevy.com/b/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/bevy/security/bevy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bevy-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.bevy.com/b/security
- group: auth
  href: https://artifacts.apis.io/bevy/security/bevy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bevy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bevy/security/bevy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bevy-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.bevy.com/b/security
- group: design
  href: https://artifacts.apis.io/bevy/lifecycle/bevy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bevy-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bevy.com/
- group: company
  title: ''
  type: Website
  url: https://www.bevy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.bevy.com/hc/en-us
- group: operate
  title: ''
  type: Support
  url: https://help.bevy.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.bevy.com/b/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bevy.com/b/pricing
- group: start
  title: ''
  type: Login
  url: https://www.bevy.com/selfserve/dashboard_selector/
- group: start
  title: ''
  type: SignUp
  url: https://www.bevy.com/b/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bevy.com/b/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bevy.com/b/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bevy/terms/bevy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bevy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bevy/privacy/bevy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bevy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bevy/compliance/bevy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bevy-compliance.yml
- group: other
  href: https://artifacts.apis.io/bevy/eligibility/bevy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bevy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bevy/ai-preferences/bevy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bevy-ai-preferences.yml
created: '2026-07-17'
description: Bevy is an enterprise community engagement platform that unifies forums, events, groups, gamification, and analytics into a single hub for building branded customer and developer communities. It layers AI agents (a Community Knowledge Agent and an Engagement Agent Hub) on top of that surface to automate member interactions and reduce manual work, and ties real-time analytics and ROI dashboards back to business impact through CRM integrations with HubSpot, Salesforce, and Marketo. Bevy also powers virtual and in-person events and maintains CMX, the community-professionals network. Customers include Twitch, Salesforce, Adobe, Atlassian, Notion, and Etsy. Bevy exposes a REST API rooted at www.bevy.com/api for programmatic access to the platform, with the reference hosted in its customer help center. The company is backed by Accel.
image: https://cdn.prod.website-files.com/685e63ed0794f09210b1963a/68714c8faca55c94844ef565_website-openg.jpg
layout: provider
modified: '2026-10-06'
name: Bevy
nav: Providers
network: true
overview: 'Bevy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Community, Community Management, and Event.


  Bevy''s developer surface includes engineering blog, documentation, support, pricing, signup flow, and 18 more developer resources.'
random_paper: 38
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 25.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 26.8
  provenance: null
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
screenshot: https://apis.io/screenshots/bevy/bevy-2026-07-25T202830.png
security:
- kind: domain-security
  name: Bevy Domain Security
  slug: bevy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bevy Vulnerability Disclosure
  slug: bevy-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Bevy Trust Center
  slug: bevy-trust-center
  summary_line: SOC 2, ISO 27001
slug: bevy
tags:
- Company
- Enterprise
- Community
- Community Management
- Event
- Engagement
- Analytics
- Software-as-a-Service
website: https://www.bevy.com/
---
