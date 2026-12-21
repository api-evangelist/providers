---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Maileroo Agentic Access
  operation_count: 5
  slug: maileroo-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://smtp.maileroo.com
  baseurl_source: declared
  description: Send transactional and bulk emails
  name: Maileroo Emails API
  slug: maileroo-emails-api
- baseURL: https://smtp.maileroo.com
  baseurl_source: declared
  description: Manage scheduled email deliveries
  name: Maileroo Scheduled API
  slug: maileroo-scheduled-api
artifact_total: 12
collections:
- collection_type: open
  name: Maileroo Email API
  slug: open-maileroo-email-api
- collection_type: open
  name: Maileroo Email Emails API
  slug: open-maileroo-emails-api
- collection_type: open
  name: Maileroo Email Emails Scheduled API
  slug: open-maileroo-scheduled-api
common:
- group: commercial
  href: https://artifacts.apis.io/maileroo/plans/maileroo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maileroo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maileroo/rate-limits/maileroo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maileroo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maileroo/finops/maileroo-finops.yml
  title: ''
  type: FinOps
  url: finops/maileroo-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.maileroo.com/
- group: agent
  href: https://artifacts.apis.io/maileroo/agentic-access/maileroo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maileroo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/maileroo/security/maileroo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maileroo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/maileroo/authentication/maileroo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maileroo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maileroo
- group: start
  title: ''
  type: Portal
  url: https://maileroo.com/email-for-developers
- group: docs
  title: ''
  type: Documentation
  url: https://maileroo.com/docs/
- group: start
  title: ''
  type: Signup
  url: https://app.maileroo.com/register
- group: start
  title: ''
  type: Login
  url: https://app.maileroo.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maileroo
- group: commercial
  title: ''
  type: Pricing
  url: https://maileroo.com/pricing
- group: agent
  title: ''
  type: LlmsText
  url: https://maileroo.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://maileroo.com/blog/feed
created: '2025-02-06'
description: Maileroo provides transactional and marketing email delivery via a developer-friendly REST API with high deliverability, SMTP relay support, email tracking, and SDKs for popular programming languages. Trusted by businesses of all sizes to handle millions of emails every month.
finops:
- has_sources: false
  method: generated
  name: Maileroo Finops
  primary_unit: request
  service_category: API
  slug: maileroo-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maileroo.png
layout: provider
modified: '2026-05-19'
name: Maileroo
nav: Providers
network: true
overview: 'Maileroo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Emails API and Scheduled API. Tagged areas include Email, Email Delivery, Marketing Email, SMTP, and Transactional Email.


  The Maileroo catalog on APIs.io includes 1 Spectral governance ruleset.


  Maileroo''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Maileroo Plans Pricing
  plan_count: 3
  slug: maileroo-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Maileroo Rate Limits
  slug: maileroo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Maileroo API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: maileroo-rules
score:
  band: thin
  composite: 37.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.85
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 59.0
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 37.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/maileroo/maileroo-2026-06-20T184856.png
security:
- kind: authentication
  name: Maileroo Authentication
  slug: maileroo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Maileroo Domain Security
  slug: maileroo-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maileroo
tags:
- Email
- Email Delivery
- Marketing Email
- SMTP
- Transactional Email
website: https://www.maileroo.com/
---
