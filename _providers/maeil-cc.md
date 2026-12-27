---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for sending calendar invites via phone number and retrieving email on acceptance.
  name: maeil API
  slug: maeil-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/maeil-cc/plans/maeil-cc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maeil-cc-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/maeil-cc/llms/maeil-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maeil-cc-llms.txt
- group: agent
  href: https://artifacts.apis.io/maeil-cc/well-known/maeil-cc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maeil-cc-well-known.yml
- group: other
  href: https://artifacts.apis.io/maeil-cc/hosts/maeil-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maeil-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/maeil-cc/vendors/maeil-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maeil-cc-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://maeil.cc/help
- group: auth
  href: https://artifacts.apis.io/maeil-cc/security/maeil-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maeil-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maeil.cc/
- group: docs
  title: ''
  type: Documentation
  url: https://maeil.cc/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maeil.cc/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maeil.cc/terms
- group: company
  title: ''
  type: Blog
  url: https://maeil.cc/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://maeil.cc/pricing
coverage:
  checked: '2026-11-17'
  detail: Documentation exists but no OpenAPI or other machine‑readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.maeil.cc/openapi.json
  - status: 404
    url: https://api.maeil.cc/openapi.yaml
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Maeil provides a phone-number based calendar invitation service that lets users book meetings via SMS. By converting a phone number into a unique email address (e.g., 5551234567@maeil.cc), invitees receive a text with a one‑tap accept or decline link, which syncs the event to their Google, Apple or Outlook calendars. The platform offers free signup, tiered plans for businesses, and integrates with existing calendar apps without requiring email exchanges. It targets professionals seeking quick, phone‑centric scheduling and includes features like AI‑assistant support, pricing tiers, FAQs, and a blog.
image: https://maeil.cc/og-image.png
layout: provider
modified: '2026-11-17'
name: maeil
nav: Providers
network: true
overview: 'maeil is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Calendar, SMS, Scheduling, and AI Assistant.


  maeil''s developer surface includes support, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: maeil Plans Pricing
  plan_count: 5
  slug: maeil-cc-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 20.4
      score: 13.0
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maeil-cc/maeil-cc-2026-12-08T225727.png
security:
- kind: domain-security
  name: maeil Domain Security
  slug: maeil-cc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maeil-cc
tags:
- Company
- Calendar
- SMS
- Scheduling
- AI Assistant
website: https://maeil.cc/
---
