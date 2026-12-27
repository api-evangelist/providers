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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 12.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Light Anchor Agentic Access
  operation_count: 1
  slug: lightanchor-ai-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Buy-safety verdict for any shop or product URL before an agent (or its human) pays.
  name: Merchant Trust Check
  slug: merchant-trust-check
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/lightanchor-ai/agentic-access/lightanchor-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightanchor-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/lightanchor-ai/rules/lightanchor-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/lightanchor-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/lightanchor-ai/conformance/lightanchor-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightanchor-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lightanchor-ai/llms/lightanchor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightanchor-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/lightanchor-ai/well-known/lightanchor-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightanchor-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/lightanchor-ai/hosts/lightanchor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightanchor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightanchor-ai/vendors/lightanchor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightanchor-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.lightanchor.ai/
- group: auth
  href: https://artifacts.apis.io/lightanchor-ai/security/lightanchor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightanchor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lightanchor.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightanchor.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightanchor.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://lightanchor.ai/blog
- group: other
  title: ''
  type: Customers
  url: https://lightanchor.ai/customers
- group: other
  title: ''
  type: Hiring
  url: https://lightanchor.ai/hiring
- group: start
  title: ''
  type: BookDemo
  url: https://lightanchor.ai/book-a-demo
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://trust.lightanchor.ai/openapi.json
  - status: 401
    url: https://app.lightanchor.ai/api/mcp
  - status: 200
    url: https://lightanchor.ai/
  reason: partner-login
  state: gated
created: '2026-11-15'
description: Light Anchor is an AI-native growth agency that helps consumer brands scale through AI agents handling ads, simulations, reports, and full‑funnel marketing automation. The team, founded by ex‑Sendbird engineers, builds proprietary AI agents to run brand growth end‑to‑end, charging partners based on revenue generated. The platform offers dashboards, attribution, and real‑time performance insights for brands looking to automate performance marketing.
image: https://lightanchor.ai/brand/og-ink-1200x630.png
layout: provider
modified: '2026-11-15'
name: Light Anchor
nav: Providers
network: true
overview: 'Light Anchor is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Growth, Automation, and Consumer Brand.


  The Light Anchor catalog on APIs.io includes 1 Spectral governance ruleset.


  Light Anchor''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Light Anchor API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: lightanchor-ai-rules
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightanchor-ai/lightanchor-ai-2026-12-08T224651.png
security:
- kind: domain-security
  name: Light Anchor Domain Security
  slug: lightanchor-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lightanchor-ai
tags:
- Artificial Intelligence
- Marketing
- Growth
- Automation
- Consumer Brand
website: https://lightanchor.ai/
---
