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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://boompop.com/
- group: company
  title: ''
  type: Blog
  url: https://boompop.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://boompop.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.boompop.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boompop.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boompop.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://boompop.com/data-security
- group: auth
  href: https://artifacts.apis.io/boompop/security/boompop-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boompop-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boompop/security/boompop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boompop-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/boompop/terms/boompop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boompop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boompop/privacy/boompop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boompop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boompop/compliance/boompop-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boompop-compliance.yml
- group: other
  href: https://artifacts.apis.io/boompop/eligibility/boompop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boompop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boompop/ai-preferences/boompop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boompop-ai-preferences.yml
created: '2026-07-17'
description: Boompop is a corporate event management and planning SaaS platform that helps companies organize offsites, conferences, team gatherings, and other business events. The platform pairs AI-powered planning tools that generate briefs, agendas, and logistics with hotel and vendor sourcing (AI-powered RFPs and rate negotiation), guest and RSVP management, itinerary and event websites, budget and expense tracking, and 24/7 AI messaging. Tiers range from a free Starter plan through a per-event Pro plan to Full Service white-glove planning with a dedicated expert. Boompop was named the 7th fastest-growing software company on the 2025 Inc. 5000 list. It is SOC 2 certified and GDPR compliant, and offers passwordless login plus Google and Microsoft single sign-on. Boompop is backed by Wing Venture Capital. Boompop does not currently publish a public API, developer portal, or API documentation.
image: https://cdn.prod.website-files.com/69a5c7e6ea7c2b056a4c8bb8/69e7be9327a6aadf2bab58fd_735dba0479354e7677da18525b927ccb_open-graph-event-planning.webp
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.boompop.com over HTTP.
  name: Boompop MCP Server
  slug: boompop
modified: '2026-07-18'
name: Boompop
nav: Providers
network: true
overview: 'Boompop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event Management, Event Planning, Corporate Events, and Hospitality.


  Boompop''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 19.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.7
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 19.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boompop/boompop-2026-07-25T203620.png
security:
- kind: domain-security
  name: Boompop Domain Security
  slug: boompop-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Boompop Trust Center
  slug: boompop-trust-center
  summary_line: SOC 2, GDPR
slug: boompop
tags:
- Company
- Event Management
- Event Planning
- Corporate Events
- Hospitality
- Travel
- Software-as-a-Service
- Meetings and Events
website: https://boompop.com/
---
