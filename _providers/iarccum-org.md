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
- group: agent
  href: https://artifacts.apis.io/iarccum-org/llms/iarccum-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iarccum-org-llms.txt
- group: other
  href: https://artifacts.apis.io/iarccum-org/hosts/iarccum-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iarccum-org-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iarccum.org/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://iarccum.org/news/
- group: auth
  href: https://artifacts.apis.io/iarccum-org/security/iarccum-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iarccum-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iarccum.org/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://iarccum.org/mcp
  - status: 200
    url: https://iarccum.org/
  reason: no-developer-program
  state: none
created: '2026-11-11'
description: IARCCUM.org is the official website of the International Anglican-Roman Catholic Commission for Unity and Mission, a joint commission of the Anglican Communion and the Dicastery for Promoting Christian Unity. It serves as an online resource centre for Anglican‑Roman Catholic relations, archiving documents, dialogues, and providing access to archives, news, and scholarly material. The site offers searchable archives, author listings, and links to partner organizations, supporting ecumenical dialogue and mission.
image: https://iarccum.org/imgs/IARCCUM_cropped_192x192.png
layout: provider
modified: '2026-11-11'
name: International Anglican-Roman Catholic Commission for Unity and Mission
nav: Providers
network: true
overview: International Anglican-Roman Catholic Commission for Unity and Mission is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Anglican, Catholic, Ecumenical, and Dialogue.
random_paper: 33
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iarccum-org/iarccum-org-2026-12-08T215728.png
security:
- kind: domain-security
  name: International Anglican-Roman Catholic Commission for Unity and Mission Domain Security
  slug: iarccum-org-domain-security
  summary_line: TLSv1.3
slug: iarccum-org
tags:
- Company
- Anglican
- Catholic
- Ecumenical
- Dialogue
- Archives
website: https://iarccum.org/
---
