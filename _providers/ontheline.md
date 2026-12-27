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
api_count: 1
apis:
- description: Ontheline provides a super‑app platform but no public developer documentation or machine‑readable API contracts were found.
  name: Ontheline API
  slug: ontheline-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ontheline/llms/ontheline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ontheline-llms.txt
- group: other
  href: https://artifacts.apis.io/ontheline/hosts/ontheline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ontheline-hosts.yml
- group: start
  title: ''
  type: Login
  url: http://ontheline.com/m/login
- group: auth
  href: https://artifacts.apis.io/ontheline/security/ontheline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontheline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ontheline.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing the API host and website.
  evidence:
  - status: 404
    url: https://api.ontheline.com/openapi.json
  - status: 404
    url: https://api.ontheline.com/openapi.yaml
  - status: 404
    url: https://ontheline.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Ontheline is a super‑app platform that unifies communication, commerce, content, and personal‑life tools into a single secure ecosystem. It offers blockchain‑backed data ownership, AI‑driven personalization, and a private, ad‑free environment where users control their digital identity and content. The platform includes features such as messaging, video calls, e‑commerce, micro‑payments, telehealth, and tools for creators, all accessible through one login across web and mobile applications. Ontheline emphasizes authenticity, safety, and user‑governed moderation, aiming to reset the internet experience toward real‑life connections and trusted interactions.
image: https://img1.wsimg.com/isteam/ip/51f8e6b1-fdc8-4d09-a46d-2bfb47a66b5a/Ontheline%20PowerPoint%20Graphic%20for%20Website.png
layout: provider
modified: '2026-12-17'
name: Ontheline
nav: Providers
network: true
overview: Ontheline is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Super App, Social, Blockchain, Artificial Intelligence, and Privacy.
random_paper: 6
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 8.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ontheline Domain Security
  slug: ontheline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ontheline
tags:
- Super App
- Social
- Blockchain
- Artificial Intelligence
- Privacy
website: https://ontheline.com
---
