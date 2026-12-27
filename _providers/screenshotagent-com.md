---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to create and manage screenshot capture projects, retrieve embed URLs, and manage API tokens.
  name: ScreenshotAgent API
  slug: screenshotagent-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/screenshotagent-com/plans/screenshotagent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/screenshotagent-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/screenshotagent-com/llms/screenshotagent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/screenshotagent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/screenshotagent-com/well-known/screenshotagent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/screenshotagent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/screenshotagent-com/hosts/screenshotagent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/screenshotagent-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://screenshotagent.com/changelog
- group: auth
  href: https://artifacts.apis.io/screenshotagent-com/security/screenshotagent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/screenshotagent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://screenshotagent.com/
- group: docs
  title: ''
  type: Documentation
  url: https://screenshotagent.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://screenshotagent.com/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://screenshotagent.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://screenshotagent.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://screenshotagent.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://screenshotagent.com/register
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bikker
- group: commercial
  href: https://artifacts.apis.io/screenshotagent-com/terms/screenshotagent-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/screenshotagent-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/screenshotagent-com/privacy/screenshotagent-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/screenshotagent-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/screenshotagent-com/eligibility/screenshotagent-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/screenshotagent-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/screenshotagent-com/ai-preferences/screenshotagent-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/screenshotagent-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/screenshotagent-com/data-license/screenshotagent-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/screenshotagent-com-data-license.yml
coverage:
  checked: '2026-10-31'
  detail: Documentation is publicly readable but no OpenAPI/GraphQL/AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://screenshotagent.com/docs/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: ScreenshotAgent provides automated screenshot capture and updating for help center, documentation, and marketing pages. It retakes UI screenshots whenever the interface changes, ensuring that product screenshots stay current across Zendesk, Intercom, and other platforms. The service supports scheduled captures, on‑demand updates, and visual annotations, helping teams maintain accurate visual assets without manual effort.
image: https://screenshotagent.com/s/006f8b82-f173-4a70-b0f2-fa0de7e6da16.png?v=8
layout: provider
modified: '2026-10-31'
name: screenshotagent-com
nav: Providers
network: true
overview: 'screenshotagent-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Automation, UI, Documentation, and Productivity.


  screenshotagent-com''s developer surface includes changelog, documentation, API reference, pricing, signup flow, and 14 more developer resources.'
plans:
- name: screenshotagent-com Plans Pricing
  plan_count: 4
  slug: screenshotagent-com-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 27.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.33
  coverage:
    artifact_dirs: 25
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/screenshotagent-com/screenshotagent-com-2026-11-03T142843.png
security:
- kind: authentication
  name: screenshotagent-com Authentication
  slug: screenshotagent-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: screenshotagent-com Domain Security
  slug: screenshotagent-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: screenshotagent-com
tags:
- Screenshots
- Automation
- UI
- Documentation
- Productivity
website: https://screenshotagent.com/
---
