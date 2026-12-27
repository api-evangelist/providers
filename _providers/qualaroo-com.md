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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/qualaroo-com/hosts/qualaroo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualaroo-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/qualaroo-com/packages/qualaroo-com-packages.yml
  title: ''
  type: SDKs
  url: packages/qualaroo-com-packages.yml
- group: build
  href: https://artifacts.apis.io/qualaroo-com/packages/qualaroo-com-packages.yml
  title: ''
  type: Packages
  url: packages/qualaroo-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://qualaroo.com/integrations/webhooks/
- group: operate
  title: ''
  type: Support
  url: https://help.qualaroo.com
- group: start
  title: ''
  type: Login
  url: https://app.qualaroo.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qualaroo
- group: auth
  href: https://artifacts.apis.io/qualaroo-com/security/qualaroo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualaroo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qualaroo.com
- group: docs
  title: ''
  type: Documentation
  url: https://qualaroo.com/features/identify-api/
- group: docs
  title: ''
  type: APIReference
  url: https://qualaroo.com/features/identify-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://qualaroo.com/create-a-survey/
- group: commercial
  title: ''
  type: Pricing
  url: https://qualaroo.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qualaroo.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qualaroo.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://qualaroo.com/blog
- group: commercial
  href: https://artifacts.apis.io/qualaroo-com/terms/qualaroo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qualaroo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qualaroo-com/eligibility/qualaroo-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qualaroo-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qualaroo-com/ai-preferences/qualaroo-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qualaroo-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qualaroo-com/data-license/qualaroo-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qualaroo-com-data-license.yml
coverage:
  checked: '2026-10-25'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://qualaroo.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-25'
description: Qualaroo provides a customer and user feedback platform offering email and in‑app surveys, AI‑powered sentiment analysis, and real‑time insights. It enables businesses to capture contextual feedback, run NPS surveys, and integrate survey data via its Identify API. The service includes features such as AI survey creator, question branching, mobile in‑app nudges, heatmaps, and advanced targeting, serving marketers, product teams, and support organizations to improve experience and conversion.
image: https://qualaroo.com/includes/assets/images/qualaroo-nudge.png
layout: provider
modified: '2026-10-25'
name: Freejit
nav: Providers
network: true
overview: 'Freejit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Feedback, Surveys, Marketing, Customer Experience, and Artificial Intelligence.


  Freejit''s developer surface includes support, documentation, API reference, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 24.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.03
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 48.2
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qualaroo-com/qualaroo-com-2026-11-03T141811.png
security:
- kind: domain-security
  name: Freejit Domain Security
  slug: qualaroo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qualaroo-com
tags:
- Feedback
- Surveys
- Marketing
- Customer Experience
- Artificial Intelligence
website: https://qualaroo.com
---
