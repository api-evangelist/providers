---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - rate-limits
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
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
asyncapis:
- description: ''
  name: Ovation Olo Webhooks
  slug: ovation-olo-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/ovation/security/ovation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ovation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ovationup.com/
- group: docs
  title: ''
  type: Documentation
  url: https://ovationup.com/integrations/
- group: docs
  title: Onboarding & Integration Guide
  type: Documentation
  url: https://ovation.gitbook.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ovationup
- group: start
  title: ''
  type: SignUp
  url: https://ovationup.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://v2.ovationup.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://ovationup.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://ovationup.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://ovationup.com/blog/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ovationup
- group: other
  title: ''
  type: X
  url: https://x.com/ovationup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ovationup.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ovationup.com/privacy-policy/
- group: auth
  title: SOC 2 Type 2 certification stated in the Data Processing Agreement
  type: Compliance
  url: https://ovationup.com/data-processing-agreement/
- group: design
  href: https://artifacts.apis.io/ovation/conformance/ovation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ovation-conformance.yml
- group: operate
  href: https://artifacts.apis.io/ovation/changelog/ovation-changelog.yml
  title: Seasonal product release notes
  type: ChangeLog
  url: changelog/ovation-changelog.yml
- group: design
  href: https://artifacts.apis.io/ovation/lifecycle/ovation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ovation-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/ovation/plans/ovation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ovation-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ovation/rate-limits/ovation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ovation-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/ovation/packages/ovation-packages.yml
  title: ''
  type: Packages
  url: packages/ovation-packages.yml
- group: design
  href: https://artifacts.apis.io/ovation/asyncapi/ovation-olo-webhooks.yml
  title: Olo webhook event catalog Ovation subscribes to
  type: Webhooks
  url: asyncapi/ovation-olo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ovation/llms/ovation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ovation-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ovation/terms/ovation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ovation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ovation/privacy/ovation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ovation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ovation/compliance/ovation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ovation-compliance.yml
- group: other
  href: https://artifacts.apis.io/ovation/eligibility/ovation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ovation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ovation/ai-preferences/ovation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ovation-ai-preferences.yml
created: '2026-06-02'
description: 'Ovation is an AI-first guest experience and feedback platform for restaurants, founded by Zack Oates and voted the #1 guest feedback platform in a RestaurantOwner.com survey. It uses a frictionless, SMS-based two-question survey to capture real-time guest sentiment on- and off-premise, then applies AI to categorize feedback across 35+ restaurant-specific topics, surface operational insights, generate guest-recovery responses, manage online reviews, and run text marketing campaigns. Ovation connects to 50+ POS, online ordering, and loyalty systems, including Olo, to source guest interactions. These are pre-built partner integrations. Ovation does operate an API — its Summer 2025 release announced API User Management, "easily create, edit, and remove users via API", and the API host api.ovationup.com is live — but no public API reference, OpenAPI definition, developer portal, or SDK is published anywhere, and anonymous calls to that host are refused. Where integration is technical
  it is inbound and partner-driven: for example, Ovation receives Olo webhook events (OrderPlaced, OrderClosed, OrderCancelled, GuestOptIn, UserOptOut, and similar) authenticated with a shared secret, and the connection is configured directly through the partner''s customer success and developer teams rather than via a self-serve Ovation API. Integration access is arranged directly with the company.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ovation.png
layout: provider
modified: '2026-08-13'
name: Ovation
nav: Providers
network: true
overview: 'Ovation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Guest Feedback, Guest Experience, Reputation Management, and SMS Marketing.


  The Ovation catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Ovation''s developer surface includes documentation, signup flow, pricing, support, engineering blog, changelog, and 22 more developer resources.'
plans:
- name: Ovation Plans Pricing
  plan_count: 0
  slug: ovation-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Ovation Rate Limits
  slug: ovation-rate-limits
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 36.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.47
  coverage:
    artifact_dirs: 20
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 26.2
  previous_composite: 36.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: UK
      standard: uk-gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 3
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ovation/ovation-2026-06-20T191237.png
security:
- kind: domain-security
  name: Ovation Domain Security
  slug: ovation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ovation
tags:
- Restaurant
- Guest Feedback
- Guest Experience
- Reputation Management
- SMS Marketing
- Analytics
website: https://ovationup.com/
---
