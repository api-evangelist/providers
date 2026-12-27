---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: open
    cli: na
    consent_identity: signal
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only public JSON and feed surface documented in Okapi''s llms.txt: one provider''s tracked breaking changes as JSON at https://www.okapi.bot/api/v1/providers/<provider>.json (title, kind, model, st'
  name: Okapi Breaking Changes Data
  slug: okapi-breaking-changes-data
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/okapi-bot/plans/okapi-bot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/okapi-bot-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/okapi-bot/conventions/okapi-bot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/okapi-bot-conventions.yml
- group: design
  href: https://artifacts.apis.io/okapi-bot/lifecycle/okapi-bot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/okapi-bot-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/okapi-bot/llms/okapi-bot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/okapi-bot-llms.txt
- group: other
  href: https://artifacts.apis.io/okapi-bot/hosts/okapi-bot-hosts.yml
  title: ''
  type: Hosts
  url: hosts/okapi-bot-hosts.yml
- group: build
  href: https://artifacts.apis.io/okapi-bot/integrations/okapi-bot-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/okapi-bot-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/okapi-bot/vendors/okapi-bot-vendors.yml
  title: ''
  type: Vendors
  url: vendors/okapi-bot-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.okapi.bot/providers/category/media/
- group: auth
  href: https://artifacts.apis.io/okapi-bot/security/okapi-bot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/okapi-bot-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.okapi.bot/
- group: company
  title: ''
  type: Blog
  url: https://www.okapi.bot/blog/
- group: start
  title: ''
  type: SignUp
  url: https://github.com/apps/okapi-agent
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.okapi.bot/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.okapi.bot/privacy/
- group: commercial
  href: https://artifacts.apis.io/okapi-bot/terms/okapi-bot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/okapi-bot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/okapi-bot/privacy/okapi-bot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/okapi-bot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/okapi-bot/eligibility/okapi-bot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/okapi-bot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/okapi-bot/ai-preferences/okapi-bot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/okapi-bot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/okapi-bot/data-license/okapi-bot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/okapi-bot-data-license.yml
created: '2026-11-05'
description: 'Okapi (okapi.bot) bills itself as "Dependabot for APIs": a free GitHub App that finds the third-party APIs an application and its AI agents call, tracks those providers'' changes, and opens a pull request with the code fix before a deprecation or breaking change lands. Its site reports reading 1,173 API providers'' own pages and tracking 841 upcoming breaking changes, and it publishes a public breaking-changes feed and provider directory. Its terms say automated use of this data goes through Okapi''s check API, which is available by emailing hello@okapi.bot. The product is in early access.'
image: https://www.okapi.bot/og.png
layout: provider
modified: '2026-11-05'
name: Okapi
nav: Providers
network: true
overview: 'Okapi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, API Change Management, Breaking Changes, Deprecation, and GitHub App.


  Okapi''s developer surface includes engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Okapi Plans Pricing
  plan_count: 1
  slug: okapi-bot-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Okapi Rate Limits
  slug: okapi-bot-rate-limits
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Okapi Authentication
  slug: okapi-bot-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Okapi Domain Security
  slug: okapi-bot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: okapi-bot
tags:
- Company
- API Change Management
- Breaking Changes
- Deprecation
- GitHub App
- Developer Tools
- API Monitoring
- AI Agents
website: https://www.okapi.bot/
---
