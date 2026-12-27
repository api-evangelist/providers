---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Zigpoll Agentic Access
  operation_count: 37
  slug: zigpoll-com-agentic-access
  summary_line: 37 operations · 16 acting
api_count: 1
apis:
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Account API from Zigpoll, for account.
  name: Zigpoll Account API
  slug: zigpoll-com-account-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Accounts API from Zigpoll, for accounts.
  name: Zigpoll Accounts API
  slug: zigpoll-com-accounts-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Commit API from Zigpoll, for commit.
  name: Zigpoll Commit API
  slug: zigpoll-com-commit-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Emails API from Zigpoll, for emails.
  name: Zigpoll Emails API
  slug: zigpoll-com-emails-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Generate Survey Link API from Zigpoll, for generate survey link.
  name: Zigpoll Generate Survey Link API
  slug: zigpoll-com-generate-survey-link-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Insights API from Zigpoll, for insights.
  name: Zigpoll Insights API
  slug: zigpoll-com-insights-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Me API from Zigpoll, for me.
  name: Zigpoll Me API
  slug: zigpoll-com-me-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Participants API from Zigpoll, for participants.
  name: Zigpoll Participants API
  slug: zigpoll-com-participants-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Poll API from Zigpoll, for poll.
  name: Zigpoll Poll API
  slug: zigpoll-com-poll-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Polls API from Zigpoll, for polls.
  name: Zigpoll Polls API
  slug: zigpoll-com-polls-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Research API from Zigpoll, for research.
  name: Zigpoll Research API
  slug: zigpoll-com-research-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Responses API from Zigpoll, for responses.
  name: Zigpoll Responses API
  slug: zigpoll-com-responses-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Send Email API from Zigpoll, for send email.
  name: Zigpoll Send Email API
  slug: zigpoll-com-send-email-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Send Sms API from Zigpoll, for send sms.
  name: Zigpoll Send Sms API
  slug: zigpoll-com-send-sms-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Slide API from Zigpoll, for slide.
  name: Zigpoll Slide API
  slug: zigpoll-com-slide-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Slides API from Zigpoll, for slides.
  name: Zigpoll Slides API
  slug: zigpoll-com-slides-api
- baseURL: https://v1.zigpoll.com
  baseurl_source: declared
  description: The Webhooks API from Zigpoll, for webhooks.
  name: Zigpoll Webhooks API
  slug: zigpoll-com-webhooks-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/zigpoll-com/capabilities/zigpoll-com-capability-edges.yml
  title: Zigpoll Business Capability Map
  type: CapabilityMap
  url: capabilities/zigpoll-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zigpoll-com/agentic-access/zigpoll-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zigpoll-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zigpoll-com/plans/zigpoll-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zigpoll-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zigpoll-com/rules/zigpoll-com-rules.yml
  title: ''
  type: Spectral
  url: rules/zigpoll-com-rules.yml
- group: design
  href: https://artifacts.apis.io/zigpoll-com/conventions/zigpoll-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zigpoll-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zigpoll.com/security
- group: auth
  href: https://artifacts.apis.io/zigpoll-com/authentication/zigpoll-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zigpoll-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/zigpoll-com/errors/zigpoll-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zigpoll-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zigpoll-com/conformance/zigpoll-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zigpoll-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zigpoll-com/llms/zigpoll-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zigpoll-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/zigpoll-com/well-known/zigpoll-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zigpoll-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/zigpoll-com/hosts/zigpoll-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zigpoll-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zigpoll-com/vendors/zigpoll-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zigpoll-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zigpoll.com/terms-and-policies
- group: auth
  title: ''
  type: Security
  url: https://www.zigpoll.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zigpoll.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zigpoll.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.zigpoll.com/use-case/media
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.zigpoll.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.zigpoll.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.zigpoll.com/reference
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.zigpoll.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zigpoll
- group: auth
  href: https://artifacts.apis.io/zigpoll-com/security/zigpoll-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zigpoll-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zigpoll-com/security/zigpoll-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zigpoll-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zigpoll.com/
created: '2026-11-29'
description: Zigpoll provides post‑purchase and on‑site survey solutions for Shopify merchants, enabling them to collect customer feedback directly after checkout or during site navigation. Their platform offers customizable survey templates, real‑time analytics, and integration with e‑commerce workflows to improve customer experience and increase conversion rates. Zigpoll’s services focus on attribution surveys, exit‑intent prompts, NPS collection, and advanced targeting, helping merchants understand buyer sentiment and drive data‑informed decisions.
image: https://www.zigpoll.com/img/zigpoll-fb-share.jpg
layout: provider
modified: '2026-11-29'
name: Zigpoll
nav: Providers
network: true
overview: 'Zigpoll publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Account API, Accounts API, Commit API, and 14 more. Tagged areas include Surveys, E-Commerce, Shopify, Customer Feedback, and Analytics.


  The Zigpoll catalog on APIs.io includes 1 Spectral governance ruleset.


  Zigpoll''s developer surface includes authentication, pricing, changelog, engineering blog, API reference, documentation, and 20 more developer resources.'
plans:
- name: Zigpoll Plans Pricing
  plan_count: 9
  slug: zigpoll-com-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Zigpoll API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: zigpoll-com-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.91
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 22.1
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 17
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Zigpoll Authentication
  slug: zigpoll-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zigpoll Domain Security
  slug: zigpoll-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zigpoll Trust Center
  slug: zigpoll-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: zigpoll-com
tags:
- Surveys
- E-Commerce
- Shopify
- Customer Feedback
- Analytics
website: https://zigpoll.com/
---
