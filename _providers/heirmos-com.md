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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Cloud memory infrastructure shared across Claude / ChatGPT / Grok
  name: Heirmos API
  slug: heirmos-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/heirmos-com/conformance/heirmos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heirmos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heirmos-com/llms/heirmos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heirmos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/heirmos-com/well-known/heirmos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heirmos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/heirmos-com/hosts/heirmos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heirmos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heirmos-com/vendors/heirmos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heirmos-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heirmos-com/security/heirmos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heirmos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heirmos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dashboard.heirmos.com/guide
- group: start
  title: ''
  type: GettingStarted
  url: https://dashboard.heirmos.com/guide
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.heirmos.com/login?utm_source=landing&utm_medium=cta&utm_content=hero&utm_campaign=en
created: '2026-11-11'
description: Heirmos provides a memory platform for coding agents, enabling context persistence across sessions for AI tools like Claude, Codex, and Cursor. The service stores decisions, preferences, and conversation context, allowing seamless handoff between sessions and agents. Users can install the CLI, obtain API keys, and integrate with MCP and various AI platforms. Heirmos emphasizes privacy, security, and easy integration, offering free tiers and support via its dashboard.
image: https://www.heirmos.com/brand/og-ko.png
layout: provider
modified: '2026-11-11'
name: Heirmos
nav: Providers
network: true
overview: 'Heirmos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Platform, and Integration.


  Heirmos'' developer surface includes documentation, getting-started guide, signup flow, and 7 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 21.4
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Heirmos Domain Security
  slug: heirmos-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: heirmos-com
tags:
- Company
- Artificial Intelligence
- Memory
- Platform
- Integration
- Privacy
website: https://heirmos.com/
---
