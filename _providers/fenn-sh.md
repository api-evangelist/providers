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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fenn provides AI‑driven visibility and remediation for businesses via a self‑service dashboard. The API surface is documented on the website but no machine‑readable contract was found.
  name: Fenn API
  slug: fenn-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fenn-sh/plans/fenn-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fenn-sh-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fenn-sh/llms/fenn-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fenn-sh-llms.txt
- group: agent
  href: https://artifacts.apis.io/fenn-sh/well-known/fenn-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fenn-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/fenn-sh/hosts/fenn-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fenn-sh-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.fenn.sh/login
- group: auth
  href: https://artifacts.apis.io/fenn-sh/security/fenn-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenn-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fenn.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://fenn.sh/about
- group: commercial
  title: ''
  type: Pricing
  url: https://fenn.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://fenn.sh/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fenn.sh/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fenn.sh/legal/privacy
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract could be found despite documentation pages.
  evidence:
  - status: 404
    url: https://api.fenn.sh/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Fenn provides AI‑driven visibility and remediation for businesses by analyzing what large language model assistants say about them. It surfaces AI‑generated mentions, drafts corrective website copy, and offers automated fixes to improve brand perception across ChatGPT, Claude, Gemini and other assistants. The platform helps agencies and brands monitor AI reputation, generate corrective content, and publish new pages to address gaps, all via a self‑service dashboard.
image: https://fenn.sh/opengraph-image.png
layout: provider
modified: '2026-11-07'
name: Fenn
nav: Providers
network: true
overview: 'Fenn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Reputation, Software-as-a-Service, and Business.


  Fenn''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Fenn Plans Pricing
  plan_count: 3
  slug: fenn-sh-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fenn Domain Security
  slug: fenn-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fenn-sh
tags:
- Artificial Intelligence
- Marketing
- Reputation
- Software-as-a-Service
- Business
website: https://fenn.sh/
---
