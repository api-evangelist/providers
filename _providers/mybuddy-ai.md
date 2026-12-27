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
  href: https://artifacts.apis.io/mybuddy-ai/hosts/mybuddy-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mybuddy-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mybuddy-ai/vendors/mybuddy-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mybuddy-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buddy.ai/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buddy.ai/en/privacy
- group: auth
  href: https://artifacts.apis.io/mybuddy-ai/security/mybuddy-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mybuddy-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buddy.ai/en/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found despite documentation pages.
  evidence:
  - status: 404
    url: https://buddy.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: MyBuddy.ai is an educational technology startup that offers AI‑powered language learning tools for children. Their platform delivers interactive English lessons through a playful, conversational interface, aiming to make language acquisition engaging and accessible. The service combines speech recognition, adaptive learning pathways, and gamified content to personalize each child’s progress. MyBuddy.ai targets parents and schools seeking modern, AI‑driven educational solutions.
image: https://umbraco.int.mybuddy.ai/media/1vsaranv/default-share-img.png
layout: provider
modified: '2026-12-16'
name: MyBuddy.ai
nav: Providers
network: true
overview: MyBuddy.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Language Learning, and Children.
random_paper: 13
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 18.4
      score: 8.2
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyBuddy.ai Domain Security
  slug: mybuddy-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mybuddy-ai
tags:
- Company
- Education
- Artificial Intelligence
- Language Learning
- Children
website: https://buddy.ai/en/
---
