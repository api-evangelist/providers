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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hostlo provides AI‑native website hosting APIs documented in the Guides section.
  name: Hostlo API
  slug: hostlo-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hostlo-ai/plans/hostlo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hostlo-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/hostlo-ai/security/hostlo-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hostlo-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hostlo-ai/llms/hostlo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hostlo-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/hostlo-ai/well-known/hostlo-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hostlo-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/hostlo-ai/well-known/hostlo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hostlo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hostlo-ai/hosts/hostlo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hostlo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/hostlo-ai/vendors/hostlo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hostlo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hostlo-ai/security/hostlo-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hostlo-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hostlo-ai/security/hostlo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hostlo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hostlo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hostlo.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://hostlo.ai/guides/publish-with-claude
- group: commercial
  title: ''
  type: Pricing
  url: https://hostlo.ai/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hostlo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hostlo.ai/privacy
coverage:
  checked: '2026-11-11'
  detail: Guides page lists API documentation but provides no OpenAPI, GraphQL, AsyncAPI, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://hostlo.ai/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hostlo provides AI‑native website hosting, allowing users to create and update sites by simply describing what they want to an AI assistant. The platform offers a free tier with three sites on a free address and a Pro tier with custom domains, higher limits, and no branding badge. Hostlo emphasizes privacy, serving static content without server‑side code or tracking, and integrates with popular AI assistants like Claude and ChatGPT.
image: https://hostlo.ai/og.png?v=af5d113593
layout: provider
modified: '2026-11-11'
name: Hostlo
nav: Providers
network: true
overview: 'Hostlo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Hosting, Artificial Intelligence, Websites, Static, and Privacy.


  Hostlo''s developer surface includes documentation, getting-started guide, pricing, and 12 more developer resources.'
plans:
- name: Hostlo Plans Pricing
  plan_count: 2
  slug: hostlo-ai-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 20.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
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
screenshot: https://apis.io/screenshots/hostlo-ai/hostlo-ai-2026-12-08T215104.png
security:
- kind: domain-security
  name: Hostlo Domain Security
  slug: hostlo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hostlo Vulnerability Disclosure
  slug: hostlo-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hostlo-ai
tags:
- Hosting
- Artificial Intelligence
- Websites
- Static
- Privacy
- Company
website: https://hostlo.ai/
---
