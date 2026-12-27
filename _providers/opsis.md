---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opsis/plans/opsis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opsis-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/opsis/llms/opsis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opsis-llms.txt
- group: other
  href: https://artifacts.apis.io/opsis/hosts/opsis-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opsis-hosts.yml
- group: build
  href: https://artifacts.apis.io/opsis/integrations/opsis-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opsis-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opsis/vendors/opsis-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opsis-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opsis/security/opsis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opsis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opsis.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opsis.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opsis.app/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://opsis.app/privacy
coverage:
  checked: '2026-12-23'
  detail: Opsis ships a consumer/prosumer desktop assistant; opsis.app, its llms.txt and sitemap describe no developer API, docs or SDK, /docs, /developers and /api return 404, and the only backend host (api-prod.opsis.app) serves app installers and a GraphQL endpoint that answers 401 to anonymous requests.
  evidence:
  - status: 200
    url: https://opsis.app/llms.txt
  - status: 404
    url: https://opsis.app/developers
  - status: 404
    url: https://opsis.app/docs
  - status: 401
    url: https://api-prod.opsis.app/v1/graphql
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Opsis (opsis.app) is a desktop app for macOS (Apple silicon) and Windows, made in Melbourne, Australia, that works out what a user needs to do next from their email, chats, calendar and screen, prepares the step on a card, and carries it out when the user presses Tab. It drafts replies from the user's own Gmail, books calendar time, writes messages in any app's message box, keeps a searchable memory of work sessions, and can start Claude Code, Codex or Cursor on a bug. Backed by Y Combinator. Opsis publishes no public developer API, SDK or MCP server; its cloud backend serves the desktop app only.
image: https://opsis.app/opengraph-image
layout: provider
modified: '2026-12-23'
name: Opsis
nav: Providers
network: true
overview: Opsis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Desktop App and AI Assistant.
plans:
- name: Opsis Plans Pricing
  plan_count: 1
  slug: opsis-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Opsis Rate Limits
  slug: opsis-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.52
      facet: regulatory
      mean: 17.9
      score: 14.4
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opsis Domain Security
  slug: opsis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opsis
tags:
- Desktop App
- AI Assistant
website: https://opsis.app
---
