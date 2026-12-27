---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Nevent platform provides a comprehensive event marketing API suite, but no machine‑readable contract was found despite public documentation.
  name: Nevent API
  slug: nevent-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.nevent.ai/
- group: commercial
  href: https://artifacts.apis.io/nevent-ai/plans/nevent-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nevent-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nevent-ai/conformance/nevent-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nevent-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nevent-ai/llms/nevent-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nevent-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/nevent-ai/well-known/nevent-ai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nevent-ai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nevent-ai/well-known/nevent-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nevent-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/nevent-ai/hosts/nevent-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nevent-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/nevent-ai/vendors/nevent-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nevent-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.nevent.ai
- group: auth
  href: https://artifacts.apis.io/nevent-ai/security/nevent-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nevent-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nevent.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://nevent.ai/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://nevent.ai/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://nevent.ai/en/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nevent.ai/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nevent.ai/en/privacy/
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's documented hosts despite accessible documentation.
  evidence:
  - status: error
    url: https://api.nevent.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nevent is a comprehensive event marketing platform offering a full CRM suite, email marketing, SMS, AI-powered chatbot, and audience insights. Designed for venues, festivals, and event organizers, it integrates ticketing, promotion, and real-time analytics to boost attendee engagement and streamline event operations.
image: https://nevent.ai/assets/img/og-home-es.jpg
layout: provider
modified: '2026-11-19'
name: Nevent
nav: Providers
network: true
overview: 'Nevent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event Marketing, CRM, Email Marketing, SMS, and AI Chatbot.


  Nevent''s developer surface includes documentation, support, getting-started guide, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: Nevent Plans Pricing
  plan_count: 3
  slug: nevent-ai-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 20.4
      score: 16.0
      weight: 0.15
    base: 26.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.06
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 26.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Nevent Domain Security
  slug: nevent-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nevent-ai
tags:
- Event Marketing
- CRM
- Email Marketing
- SMS
- AI Chatbot
- Audience Insights
website: https://nevent.ai/
---
