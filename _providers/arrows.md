---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API documentation is listed but no machine‑readable contract was found.
  name: Arrows API
  slug: arrows-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://arrows.to/security/
- group: design
  href: https://artifacts.apis.io/arrows/conformance/arrows-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arrows-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arrows/llms/arrows-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arrows-llms.txt
- group: agent
  href: https://artifacts.apis.io/arrows/well-known/arrows-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arrows-well-known.yml
- group: other
  href: https://artifacts.apis.io/arrows/hosts/arrows-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arrows-hosts.yml
- group: other
  href: https://artifacts.apis.io/arrows/vendors/arrows-vendors.yml
  title: ''
  type: Vendors
  url: vendors/arrows-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://arrows.to/security/
- group: auth
  href: https://artifacts.apis.io/arrows/security/arrows-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/arrows-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/arrows/security/arrows-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arrows-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arrows.to/
- group: docs
  title: ''
  type: Documentation
  url: https://help.arrows.to/
- group: commercial
  title: ''
  type: Pricing
  url: https://arrows.to/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arrows.to/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arrows.to/privacy/
- group: company
  title: ''
  type: Blog
  url: https://arrows.to/resources/
- group: start
  title: ''
  type: GettingStarted
  url: https://arrows.to/schedule-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://help.arrows.to/
- group: company
  title: ''
  type: About
  url: https://arrows.to/about/
- group: commercial
  href: https://artifacts.apis.io/arrows/terms/arrows-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arrows-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arrows/privacy/arrows-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arrows-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arrows/compliance/arrows-compliance.yml
  title: ''
  type: Attestations
  url: compliance/arrows-compliance.yml
- group: other
  href: https://artifacts.apis.io/arrows/eligibility/arrows-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arrows-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arrows/ai-preferences/arrows-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arrows-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arrows/data-license/arrows-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arrows-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: No OpenAPI, AsyncAPI, GraphQL or other machine‑readable contract was found despite public documentation pages.
  evidence:
  - status: 200
    url: https://arrows.to/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Arrows builds AI‑driven sales agents that create and execute dynamic game‑plans for each deal, automating follow‑ups, CRM updates, and workflow steps so sales teams can focus on selling. Founded in 2018, backed by operators from Twilio, Trello, and other tech leaders, the platform integrates with major CRMs and offers a knowledge base, pricing, and customer resources.
image: https://arrows.to/assets/og/generated/homepage.jpg
layout: provider
modified: '2026-10-29'
name: Arrows
nav: Providers
network: true
overview: 'Arrows is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sales, Artificial Intelligence, Automation, CRM, and Software-as-a-Service.


  Arrows'' developer surface includes documentation, pricing, engineering blog, getting-started guide, support, and 19 more developer resources.'
random_paper: 30
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.99
  coverage:
    artifact_dirs: 19
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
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
  previous_composite: 29.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arrows/arrows-2026-11-03T121126.png
security:
- kind: domain-security
  name: Arrows Domain Security
  slug: arrows-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Arrows Trust Center
  slug: arrows-trust-center
  summary_line: SOC 2, GDPR
slug: arrows
tags:
- Sales
- Artificial Intelligence
- Automation
- CRM
- Software-as-a-Service
- Productivity
website: https://arrows.to/
---
