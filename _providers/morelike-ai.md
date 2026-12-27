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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Connector API for MoreLike enabling AI assistants to access user watch data.
  name: MoreLike API
  slug: morelike-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/morelike-ai/well-known/morelike-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/morelike-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/morelike-ai/hosts/morelike-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/morelike-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/morelike-ai/security/morelike-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/morelike-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://morelike.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://morelike.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://morelike.ai/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://morelike.ai/agent-setup
coverage:
  checked: '2026-11-19'
  detail: Provider documentation exists but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://morelike.ai/agent-setup
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: MoreLike is an AI‑powered watch‑tracker that lets users record the TV shows and movies they love, then generates personalized recommendations through a conversational interface. Users can connect their existing watch history from services like TV Time, and interact with the service via popular AI assistants such as Claude, ChatGPT, and Grok. The platform offers a free tier with basic features and paid plans for advanced customization, emphasizing privacy‑first data handling and no advertising.
image: https://morelike.ai/og-image.png
layout: provider
modified: '2026-11-19'
name: MoreLike
nav: Providers
network: true
overview: 'MoreLike is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Watch-Tracker, Media, and Personalization.


  MoreLike''s developer surface includes getting-started guide and 6 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 11.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoreLike Domain Security
  slug: morelike-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: morelike-ai
tags:
- Company
- Artificial Intelligence
- Watch-Tracker
- Media
- Personalization
website: https://morelike.ai/
---
