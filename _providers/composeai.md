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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/composeai/hosts/composeai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/composeai-hosts.yml
- group: other
  href: https://artifacts.apis.io/composeai/vendors/composeai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/composeai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.compose.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.compose.ai/privacy-policy
- group: auth
  href: https://artifacts.apis.io/composeai/security/composeai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/composeai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://compose.ai
coverage:
  checked: '2026-12-14'
  detail: The provider’s developer documentation is only available via a JavaScript‑rendered Notion page that cannot be fetched machine‑readably.
  evidence:
  - status: unreachable
    url: https://composeai.notion.site/Compose-AI-API-Documentation-xxxx
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: Compose AI provides an AI‑powered writing assistant that integrates into browsers and popular tools to autocomplete text, personalize style, and boost productivity. The free Chrome extension helps users draft emails, documents, and messages faster, while a premium tier adds advanced personalization features. Backed by Y Combinator, Compose AI serves thousands of teams and hundreds of thousands of individual users, emphasizing privacy and data security.
layout: provider
modified: '2026-12-14'
name: Compose.ai
nav: Providers
network: true
overview: Compose.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Writing, Chrome Extension, Text Autocomplete, and Personalization.
random_paper: 0
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 6.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Compose.ai Domain Security
  slug: composeai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: composeai
tags:
- AI Writing
- Chrome Extension
- Text Autocomplete
- Personalization
website: https://compose.ai
---
