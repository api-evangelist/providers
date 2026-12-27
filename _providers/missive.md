---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Missive Agentic Access
  operation_count: 19
  slug: missive-agentic-access
  summary_line: 19 operations · 8 acting
api_count: 1
apis:
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: Create and retrieve analytics reports
  name: Missive Analytics API
  slug: missive-analytics-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: List available contact books
  name: Missive Contact Books API
  slug: missive-contact-books-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: List contact groups and organizations
  name: Missive Contact Groups API
  slug: missive-contact-groups-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: Manage contacts and contact data
  name: Missive Contacts API
  slug: missive-contacts-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: Manage conversations in the inbox
  name: Missive Conversations API
  slug: missive-conversations-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: Create and delete draft messages
  name: Missive Drafts API
  slug: missive-drafts-api
- baseURL: https://public.missiveapp.com/v1/
  baseurl_source: declared
  description: Create messages in custom channels
  name: Missive Messages API
  slug: missive-messages-api
artifact_total: 25
collections:
- collection_type: open
  name: Missive REST Analytics API
  slug: open-missive-analytics-api
- collection_type: open
  name: Missive REST Analytics Contact Books API
  slug: open-missive-contact-books-api
- collection_type: open
  name: Missive REST Analytics Contact Groups API
  slug: open-missive-contact-groups-api
- collection_type: open
  name: Missive REST Analytics Contacts API
  slug: open-missive-contacts-api
- collection_type: open
  name: Missive REST Analytics Conversations API
  slug: open-missive-conversations-api
- collection_type: open
  name: Missive REST Analytics Drafts API
  slug: open-missive-drafts-api
- collection_type: open
  name: Missive REST Analytics Messages API
  slug: open-missive-messages-api
common:
- group: other
  href: https://artifacts.apis.io/missive/capabilities/missive-capability-edges.yml
  title: Missive Business Capability Map
  type: CapabilityMap
  url: capabilities/missive-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/missive/agentic-access/missive-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/missive-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/missive/security/missive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/missive-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/missive/security/missive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/missive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/missive/security/missive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/missive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/missive/authentication/missive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/missive-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://missiveapp.com
- group: docs
  title: ''
  type: Documentation
  url: https://missiveapp.com/docs/developers/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/missive
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/missive-app
- group: company
  title: ''
  type: Blog
  url: https://missiveapp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://missiveapp.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.missiveapp.com/
- group: other
  title: ''
  type: X
  url: https://twitter.com/missiveapp
- group: commercial
  href: https://artifacts.apis.io/missive/plans/missive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/missive-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/missive/rate-limits/missive-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/missive-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/missive/finops/missive-finops.yml
  title: ''
  type: FinOps
  url: finops/missive-finops.yml
- group: other
  href: https://artifacts.apis.io/missive/compliance/missive-compliance.yml
  title: ''
  type: Attestations
  url: compliance/missive-compliance.yml
created: '2026-06-12'
description: Missive is a team inbox and collaboration platform that brings email, SMS, WhatsApp, Instagram, Facebook Messenger, and live chat into one unified workspace. It provides a REST API for managing conversations, messages, contacts, labels, drafts, analytics, and automation rules, enabling teams to integrate Missive into business workflows. The API supports webhooks for real-time event notifications, custom channels for integrating external communication sources, and UI/iFrame integrations via JavaScript. Developers can automate drafts, sync contacts, generate analytics reports, and build custom integrations with the platform.
finops:
- has_sources: true
  method: derived
  name: Missive Finops
  primary_unit: user
  service_category: ''
  slug: missive-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/missive.png
jsonld:
- class_count: 77
  name: Missive Context
  property_count: 0
  slug: missive-context
layout: provider
modified: '2026-06-12'
name: Missive
nav: Providers
network: true
overview: 'Missive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analytics API, Contact Books API, Contact Groups API, and 4 more. Tagged areas include Team Inbox, Collaboration, Email, Messaging, and Conversations.


  The Missive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Missive''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Missive Plans Pricing
  plan_count: 3
  slug: missive-plans-pricing
- name: Missive Price Estimates
  plan_count: 0
  slug: missive-price-estimates
random_paper: 8
rate_limits:
- limit_count: 5
  name: Missive Rate Limits
  slug: missive-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Missive API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: missive-rules
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.2
  coverage:
    artifact_dirs: 23
    catalog_earned: 76.5
    catalog_earned_first_party: 24.0
    catalog_gap: 38.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 13.6
    contract_quality: 60.6
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 46.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/missive/missive-2026-06-20T185610.png
security:
- kind: authentication
  name: Missive Authentication
  slug: missive-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Missive Domain Security
  slug: missive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Missive Vulnerability Disclosure
  slug: missive-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Missive Trust Center
  slug: missive-trust-center
  summary_line: SOC 2, GDPR
slug: missive
tags:
- Team Inbox
- Collaboration
- Email
- Messaging
- Conversations
- Contacts
- Webhook
- Automation
- REST API
website: https://missiveapp.com
---
