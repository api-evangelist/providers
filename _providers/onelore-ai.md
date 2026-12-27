---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/onelore-ai/plans/onelore-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onelore-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/onelore-ai/llms/onelore-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onelore-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/onelore-ai/well-known/onelore-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onelore-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/onelore-ai/well-known/onelore-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onelore-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/onelore-ai/hosts/onelore-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onelore-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/onelore-ai/security/onelore-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/onelore-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/onelore-ai/security/onelore-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onelore-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onelore.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://onelore.ai/get-started
- group: commercial
  title: ''
  type: Pricing
  url: https://onelore.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://onelore.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://onelore.ai/security
- group: operate
  title: ''
  type: Support
  url: https://onelore.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://onelore.ai/terms
coverage:
  checked: '2026-11-20'
  detail: Provider documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://onelore.ai/
  - status: 0
    url: https://api.onelore.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: OneLore provides a shared context layer for AI agents and teams, enabling consistent knowledge across chats, tasks, and projects. It allows users to switch AI models while preserving context, supports collaborative project documentation, and offers secure, customizable data storage. Built by SolidKey AB in Sweden, OneLore aims to streamline multi‑agent workflows and reduce prompt duplication.
image: https://onelore.ai/opengraph-image.png?opengraph-image.1fldlmjwplkbi.png
layout: provider
modified: '2026-11-19'
name: OneLore
nav: Providers
network: true
overview: 'OneLore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Context, Data Management, and Software-as-a-Service.


  OneLore''s developer surface includes getting-started guide, pricing, support, and 11 more developer resources.'
plans:
- name: OneLore Plans Pricing
  plan_count: 3
  slug: onelore-ai-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 21.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.89
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneLore Domain Security
  slug: onelore-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OneLore Vulnerability Disclosure
  slug: onelore-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: onelore-ai
tags:
- Artificial Intelligence
- Collaboration
- Context
- Data Management
- Software-as-a-Service
website: https://onelore.ai/
---
