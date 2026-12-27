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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://growtherapy.com
- group: company
  title: ''
  type: AboutUs
  url: https://growtherapy.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://growtherapy.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.growtherapy.com/clients/en/
- group: operate
  title: ''
  type: Support
  url: https://growtherapy.jotform.com/grow-support/contact-us
- group: start
  title: ''
  type: Login
  url: https://provider.growtherapy.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growtherapy.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growtherapy.com/legal/privacy-policies/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.growtherapy.com
- group: design
  href: https://artifacts.apis.io/grow-therapy/lifecycle/grow-therapy-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/grow-therapy-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/grow-therapy/security/grow-therapy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grow-therapy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/grow-therapy/terms/grow-therapy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grow-therapy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grow-therapy/privacy/grow-therapy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grow-therapy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grow-therapy/eligibility/grow-therapy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grow-therapy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grow-therapy/ai-preferences/grow-therapy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grow-therapy-ai-preferences.yml
created: '2026-07-17'
description: 'Grow Therapy is a mental-health platform that connects individuals with licensed therapists and prescribers, offering virtual and in-person talk therapy plus medication management in one insurance-integrated experience. The company operates a two-sided marketplace: a client-facing product for finding, booking, and paying for care (with insurance verification and an average session cost around $21 for covered clients) and a provider portal that gives clinicians scheduling, billing, telehealth, and practice-management tooling. Grow also partners with employers, physicians, and payors on B2B mental-health access. It was surfaced as a portfolio company of Menlo Ventures and added to the API Evangelist network; Grow Therapy publishes a public Statuspage but does not expose a public developer API, so this profile captures its company identity, operational transparency, and domain-security posture rather than API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grow-therapy.png
layout: provider
mcp_servers:
- description: Remote MCP server at growtherapy.com over HTTP.
  name: Grow Therapy MCP Server
  slug: grow-therapy
modified: '2026-07-19'
name: Grow Therapy
nav: Providers
network: true
overview: 'Grow Therapy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mental Health, Telehealth, Healthcare, and Therapy.


  Grow Therapy''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.7
    operational_transparency: 14.3
  previous_composite: 16.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grow-therapy/grow-therapy-2026-07-25T220403.png
security:
- kind: domain-security
  name: Grow Therapy Domain Security
  slug: grow-therapy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grow-therapy
tags:
- Company
- Mental Health
- Telehealth
- Healthcare
- Therapy
- Medication Management
- Insurance
- Marketplace
- Behavioral Health
website: https://growtherapy.com
---
