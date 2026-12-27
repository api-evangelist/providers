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
  band: agent-aware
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
    event_surface_described: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'NIP-01 defines the core Nostr protocol: event format (id, pubkey, created_at, kind, tags, content, sig), client-to-relay messages (EVENT, REQ, CLOSE), and relay-to-client messages (EVENT, OK, EOSE, CL'
  name: Nostr Protocol (NIP-01)
  slug: nostr-protocol
- description: NIPs are the standards documents that extend Nostr beyond the core protocol. They define event kinds (text notes, reactions, zaps, long-form articles, DMs, calendar events, marketplaces), client behav
  name: Nostr Implementation Possibilities (NIPs)
  slug: nostr-nips
- description: 'A Nostr relay is a WebSocket server that accepts signed events, stores them subject to its own policy, and responds to subscription filters from clients. The relay surface is intentionally minimal: no'
  name: Nostr Relay WebSocket Interface
  slug: relay-interface
- description: 'nostr-tools is the de-facto JavaScript/TypeScript library for Nostr clients and bots. It implements event creation, signing, relay connections, subscription filters, and many common NIPs, and is used '
  name: nostr-tools JavaScript Library
  slug: nostr-tools
artifact_total: 10
asyncapis:
- description: AsyncAPI definition of the canonical Nostr relay-client protocol as specified by NIP-01 (basic protocol) and NIP-42 (authentication). Nostr relays expose a single WebSocket endpoint that exchanges JSO
  name: Nostr Relay Protocol
  slug: nostr-asyncapi
common:
- group: commercial
  href: https://artifacts.apis.io/nostr/plans/nostr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nostr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nostr/rate-limits/nostr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nostr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nostr/finops/nostr-finops.yml
  title: ''
  type: FinOps
  url: finops/nostr-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/nbd-wtf/nostr-tools/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/nbd-wtf/nostr-tools/releases
- group: commercial
  title: Unlicense
  type: License
  url: https://github.com/nbd-wtf/nostr-tools/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/nostr/security/nostr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nostr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nostr.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nostr-protocol
- group: docs
  title: ''
  type: Specification
  url: https://github.com/nostr-protocol/nips
- group: docs
  title: ''
  type: ProtocolReference
  url: https://github.com/nostr-protocol/nostr
- group: other
  title: ''
  type: AppDirectory
  url: https://nostrapps.com/
- group: other
  title: ''
  type: SoftwareDirectory
  url: https://nostr.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://start.njump.me/
- group: other
  title: ''
  type: NetworkExplorer
  url: https://nostr.band/
- group: other
  title: ''
  type: OriginalEssay
  url: https://fiatjaf.com/nostr.html
- group: agent
  title: ''
  type: LlmsText
  url: https://nostr.com/llms.txt
created: '2026-05-23'
description: Nostr (Notes and Other Stuff Transmitted by Relays) is an open, permissionless protocol for censorship-resistant social and messaging applications. Identity is a public/private keypair; content is a signed JSON event; transport is a WebSocket connection to one or more relays. There is no central server, no canonical API, and no organization that owns the protocol — only a set of community-defined NIPs (Nostr Implementation Possibilities) describing event kinds, relay behavior, and client conventions. A large ecosystem of clients (Damus, Amethyst, Coracle, Yakihonne, Nostur, Iris), relay implementations (strfry, nostream, khatru), and language libraries (nostr-tools for JS, python-nostr, go-nostr, rust-nostr, NDK) has formed around the protocol. Nostr is profiled here through its specifications and reference implementations rather than a vendor API.
finops:
- has_sources: false
  method: generated
  name: Nostr Finops
  primary_unit: ''
  service_category: API
  slug: nostr-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nostr.png
layout: provider
modified: '2026-05-29'
name: Nostr
nav: Providers
network: true
overview: 'Nostr is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Protocol (NIP-01), Relay WebSocket Interface, and 2 more. Tagged areas include Nostr, Decentralized Social, Open Protocol, Relay, and WebSocket.


  The Nostr catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Nostr''s developer surface includes getting-started guide and 16 more developer resources.'
plans:
- name: Nostr Plans Pricing
  plan_count: 1
  slug: nostr-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 2
  name: Nostr Rate Limits
  slug: nostr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Nostr — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: nostr-asyncapi-spectral-rules
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    - against: base
      contribution: 0.17
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 23.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 11
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 11.4
    contract_quality: 40.6
    developer_ergonomics: 0.0
    discoverability: 78.6
    operational_transparency: 23.8
  open_source:
    applies: true
    score: 25.0
  previous_composite: 21.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nostr/nostr-2026-06-20T190421.png
security:
- kind: domain-security
  name: Nostr Domain Security
  slug: nostr-domain-security
  summary_line: TLSv1.3
slug: nostr
tags:
- Nostr
- Decentralized Social
- Open Protocol
- Relay
- WebSocket
- Signed Events
- NIP
- Censorship Resistant
- Self-Sovereign Identity
- Real-Time
website: https://nostr.com/
---
