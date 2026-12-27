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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Working Memory platform providing AI‑augmented memory services. Documentation is at https://workingmemory.ai/ but no machine‑readable contract was found.
  name: Working Memory API
  slug: working-memory-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/workingmemory-ai/changelog/workingmemory-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/workingmemory-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/workingmemory-ai/llms/workingmemory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workingmemory-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/workingmemory-ai/well-known/workingmemory-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workingmemory-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/workingmemory-ai/hosts/workingmemory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workingmemory-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/workingmemory-ai/vendors/workingmemory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workingmemory-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://workingmemory.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/workingmemory-ai/security/workingmemory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workingmemory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://workingmemory.ai/
- group: company
  title: ''
  type: Blog
  url: https://workingmemory.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://workingmemory.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://workingmemory.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://workingmemory.ai/security
coverage:
  checked: '2026-11-29'
  detail: The provider's documentation site https://workingmemory.ai/ returns HTML with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://workingmemory.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Working Memory provides a privacy‑first AI memory platform that captures, encrypts, and recalls team decisions, brand voice, and contextual information across multiple large language models such as Claude, ChatGPT, and Gemini. It automatically records the "why" behind choices, enabling teams to avoid re‑explaining context and saving token costs. The service offers a flat‑rate subscription with unlimited storage, secure encryption, and exportable data, positioning itself as a single source of truth for marketing and product teams.
image: https://workingmemory.ai/_astro/og-image.Br5pVcNP.png
layout: provider
modified: '2026-11-28'
name: Working Memory
nav: Providers
network: true
overview: 'Working Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Memory, context capture, Marketing Tools, Privacy, and token savings.


  Working Memory''s developer surface includes changelog, engineering blog, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Working Memory Domain Security
  slug: workingmemory-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: workingmemory-ai
tags:
- AI Memory
- context capture
- Marketing Tools
- Privacy
- token savings
website: https://workingmemory.ai/
---
