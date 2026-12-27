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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 2
  name: InfoLang Inc. Agentic Access
  operation_count: 133
  slug: infolang-ai-agentic-access
  summary_line: 133 operations · 83 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Cursor-paginated audit feed of workspace events. Read-only — all three lanes.
  name: InfoLang Inc. Activity API
  slug: infolang-ai-activity-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: The published plan catalog, Stripe checkout and customer-portal links, plus the webhook sink. `GET /v2/plans` is the one PUBLIC route here — a catalog is the same for everybody, and a client that cann
  name: InfoLang Inc. Billing API
  slug: infolang-ai-billing-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: 'The coordination layer for agent fleets, served beside the memory API under /coord/v1: an append-only assertion store with enforced authority ordering (operator > observation > inference — authority o'
  name: InfoLang Inc. Canon API
  slug: infolang-ai-canon-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: 'Ingest connectors: the gateway acting as an OAuth CLIENT toward Google Drive and Notion, so a workspace can pull documents from a source instead of uploading them. Provider tokens are stored encrypted'
  name: InfoLang Inc. Connectors API
  slug: infolang-ai-connectors-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: WHETHER TWO KEYS NAME ONE FACT — `il-correspondence` pointed at Phase 1's subject keys. Subject-key drift (two agents writing `fact:convoy-departure` and `fact:convoy-departs`) silently splits one fac
  name: InfoLang Inc. Correspondences API
  slug: infolang-ai-correspondences-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: The ledger of what was TOLD TO WHOM — `il-disclosure` pointed at memory. Records that speech occurred to an exact audience; it does NOT record, and nothing here implies, that the audience received, re
  name: InfoLang Inc. Disclosures API
  slug: infolang-ai-disclosures-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Unauthenticated liveness and readiness probes.
  name: InfoLang Inc. Health API
  slug: infolang-ai-health-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Who am I, and what can this credential reach. `whoami` answers on all three lanes; `me` and `bootstrap` are session-only.
  name: InfoLang Inc. Identity API
  slug: infolang-ai-identity-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Bulk intake of a zip archive or individual files, chunked into Kairos memories. Session-only; requires Member.
  name: InfoLang Inc. Ingest API
  slug: infolang-ai-ingest-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: WHAT IS STILL BEING ASKED — `il-inquiry` pointed at the corpus. Every knowledge system files the answer and throws the question away, and is then structurally unable to say what is OUTSTANDING, who na
  name: InfoLang Inc. Inquiries API
  slug: infolang-ai-inquiries-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: The raw Kairos surface, proxied verbatim under /v1 and /mcp and authenticated with an API key. Request and response shapes are owned by Kairos, not by this gateway.
  name: InfoLang Inc. Kairos passthrough API
  slug: infolang-ai-kairos-passthrough-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: API key lifecycle. Session-only. Secrets are returned exactly once, at mint time, and never again.
  name: InfoLang Inc. Keys API
  slug: infolang-ai-keys-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Grants on a workspace. Session-only; mutations require Admin, and only an Owner may grant or remove the Owner role.
  name: InfoLang Inc. Members API
  slug: infolang-ai-members-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: List, search and enumerate stored memories. Class A — all three lanes, proxied to Kairos.
  name: InfoLang Inc. Memories API
  slug: infolang-ai-memories-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: The OAuth 2.1 authorization server — how a HUMAN connects an MCP client (Claude, an IDE) without pasting a machine key. Discovery documents, RFC 7591 dynamic client registration, a PKCE-mandatory auth
  name: InfoLang Inc. OAuth API
  slug: infolang-ai-oauth-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: 'Console-only affordance: run one primitive from a positional `args` envelope and get the result plus billing headers and observed latency. Session-only.'
  name: InfoLang Inc. Playground API
  slug: infolang-ai-playground-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: World-phases, and which memories are governed by them — `il-regime`'s applicability algebra pointed at memory. A regime is an exact NAMED context (mission phase, jurisdiction, classification level, re
  name: InfoLang Inc. Regimes API
  slug: infolang-ai-regimes-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: 'The /v1 runtime primitives re-exposed under /v2 with lane-portable auth and the v2 error envelope. All three lanes. Bodies are validated against the pinned kairos-runtime schemas; response bodies are '
  name: InfoLang Inc. Runtime API
  slug: infolang-ai-runtime-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Metered usage and plan inclusions. Read-only — all three lanes.
  name: InfoLang Inc. Usage API
  slug: infolang-ai-usage-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: WHY a memory stands, and what falls with it — `il-warrant`'s support/defeat algebra pointed at memory. An edge is an exact, stated REASON; withdrawing one is an append, never a delete, so the reason a
  name: InfoLang Inc. Warrants API
  slug: infolang-ai-warrants-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: 'Outbound event subscriptions: management, Stripe-compatible HMAC signing, the delivery log and replay. All three lanes, gated on `webhooks:read` / `webhooks:write`. Memory text is excluded from payloa'
  name: InfoLang Inc. Webhooks API
  slug: infolang-ai-webhooks-api
- baseURL: https://api.infolang.ai
  baseurl_source: declared
  description: Workspace CRUD. Session-only. Kairos is the source of truth and is written first; Supabase holds the name and ownership metadata. A new workspace inherits its OWNER's account plan.
  name: InfoLang Inc. Workspaces API
  slug: infolang-ai-workspaces-api
artifact_total: 27
common:
- group: agent
  href: https://artifacts.apis.io/infolang-ai/agentic-access/infolang-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/infolang-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/infolang-ai/plans/infolang-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/infolang-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/infolang-ai/rules/infolang-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/infolang-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/infolang-ai/vocabulary/infolang-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/infolang-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/infolang-ai/errors/infolang-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/infolang-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/infolang-ai/conformance/infolang-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/infolang-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/infolang-ai/well-known/infolang-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/infolang-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/infolang-ai/hosts/infolang-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/infolang-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/infolang-ai/vendors/infolang-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/infolang-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://infolang.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://infolang.ai/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://infolang.ai/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://infolang.ai/developers
- group: company
  title: ''
  type: Blog
  url: https://infolang.ai/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.infolang.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.infolang.ai/python/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.infolang.ai/
- group: auth
  href: https://artifacts.apis.io/infolang-ai/authentication/infolang-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/infolang-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/infolang-ai/security/infolang-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infolang-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://infolang.ai/
created: '2026-11-12'
description: InfoLang provides a semantic search datalake platform that ingests raw corpora—documents, PDFs, transcripts, code—and encodes them into meaning‑based records. Users can query by intent, recall relevant passages, and integrate with AI agents via a console or API. The service offers a playground, enterprise deployment, and upcoming 20‑million‑token context model Arkhe, enabling large‑scale retrieval and reasoning over terabytes of data.
image: https://infolang.ai/og-image.jpg
layout: provider
modified: '2026-11-12'
name: InfoLang Inc.
nav: Providers
network: true
overview: 'InfoLang Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Activity API, Billing API, Canon API, and 19 more. Tagged areas include Semantic Search, Data Lake, AI Agents, and Enterprise Data.


  The InfoLang Inc. catalog on APIs.io includes 1 Spectral governance ruleset.


  InfoLang Inc.''s developer surface includes pricing, engineering blog, API reference, getting-started guide, documentation, authentication, and 14 more developer resources.'
plans:
- name: InfoLang Inc. Plans Pricing
  plan_count: 4
  slug: infolang-ai-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: InfoLang Inc. API Rules
  rule_count: 54
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 14
  slug: infolang-ai-rules
score:
  band: developing
  composite: 45.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 42.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.51
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 53.5
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 4.5
      total: 22
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/infolang-ai/infolang-ai-2026-12-08T220518.png
security:
- kind: authentication
  name: InfoLang Inc. Authentication
  slug: infolang-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: InfoLang Inc. Domain Security
  slug: infolang-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: infolang-ai
tags:
- Semantic Search
- Data Lake
- AI Agents
- Enterprise Data
website: https://infolang.ai/
---
