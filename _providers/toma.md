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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.toma.com/
- group: auth
  href: https://artifacts.apis.io/toma/security/toma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/toma-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.toma.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.toma.com/
- group: design
  href: https://artifacts.apis.io/toma/lifecycle/toma-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toma-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/toma/conformance/toma-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toma-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toma/llms/toma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toma-llms.txt
- group: auth
  href: https://artifacts.apis.io/toma/well-known/toma-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toma-security.txt
- group: agent
  href: https://artifacts.apis.io/toma/well-known/toma-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toma-well-known.yml
- group: other
  href: https://artifacts.apis.io/toma/hosts/toma-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/toma-hosts.yml
- group: other
  href: https://artifacts.apis.io/toma/vendors/toma-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/toma-vendors.yml
- group: build
  href: https://artifacts.apis.io/toma/packages/toma-packages.yml
  title: ''
  type: SDKs
  url: packages/toma-packages.yml
- group: build
  href: https://artifacts.apis.io/toma/packages/toma-packages.yml
  title: ''
  type: Packages
  url: packages/toma-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.toma.com/
- group: auth
  href: https://artifacts.apis.io/toma/security/toma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/toma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/toma/security/toma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toma-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.toma.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.toma.com/feed.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/toma
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.toma.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.toma.com/terms
- group: operate
  title: ''
  type: Support
  url: mailto:support@toma.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/TomaAuto
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/toma-ai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCwHNB6kSsmFEJZ_fBd2DqLw
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.toma.com/?tab=subprocessors
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.toma.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.toma.com/delete-my-data
coverage:
  checked: '2026-12-24'
  detail: Toma sells its dealership voice and chat AI as an enterprise product with no public API or developer docs; toma.com, its llms.txt and sitemap list only marketing, blog, case-study and legal pages, and api.toma.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://www.toma.com/llms.txt
  - status: 200
    url: https://www.toma.com/sitemap.xml
  - status: 404
    url: https://api.toma.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Toma (Toma, Inc.) builds AI Coworkers for automotive enterprises: voice and text AI agents that answer inbound dealership calls, run outbound campaigns, work leads through to booked service and sales appointments, send appointment reminders and support the deal desk, plus an AI Web Chat widget embedded on dealer websites. Backed by Y Combinator and Andreessen Horowitz. Toma publishes no public API or developer documentation; it integrates with dealers'' DMS, CRM and OEM systems and publishes open-source audio, voice-activity and Auto-lead Data Format (ADF) libraries on GitHub.'
image: https://www.toma.com/og/home.png
layout: provider
modified: '2026-12-24'
name: Toma
nav: Providers
network: true
overview: 'Toma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, Automotive, and Car Dealerships.


  Toma''s developer surface includes engineering blog, support, YouTube channel, and 25 more developer resources.'
plans:
- name: Toma Plans Pricing
  plan_count: 0
  slug: toma-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Toma Rate Limits
  slug: toma-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 17.9
      score: 39.3
      weight: 0.15
    base: 21.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.48
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Toma Domain Security
  slug: toma-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Toma Vulnerability Disclosure
  slug: toma-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Toma Trust Center
  slug: toma-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, PCI DSS v4, GDPR
slug: toma
tags:
- Company
- Artificial Intelligence
- Voice AI
- Automotive
- Car Dealerships
- Conversational AI
- Customer Service
website: https://www.toma.com/
---
