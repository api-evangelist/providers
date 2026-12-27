---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/postgate-ai-com/plans/postgate-ai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postgate-ai-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://postgate-ai.com/trust
- group: design
  href: https://artifacts.apis.io/postgate-ai-com/conformance/postgate-ai-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postgate-ai-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/postgate-ai-com/well-known/postgate-ai-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postgate-ai-com-security.txt
- group: agent
  href: https://artifacts.apis.io/postgate-ai-com/well-known/postgate-ai-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postgate-ai-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/postgate-ai-com/hosts/postgate-ai-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postgate-ai-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://postgate-ai.com/security
- group: auth
  href: https://artifacts.apis.io/postgate-ai-com/security/postgate-ai-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/postgate-ai-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/postgate-ai-com/security/postgate-ai-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postgate-ai-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postgate-ai-com/security/postgate-ai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postgate-ai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postgate-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://postgate-ai.com/mcp-server-exchange
- group: docs
  title: ''
  type: APIReference
  url: https://postgate-ai.com/mcp-server-exchange
- group: start
  title: ''
  type: GettingStarted
  url: https://postgate-ai.com/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://postgate-ai.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postgate-ai.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postgate-ai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://postgate-ai.com/contact
coverage:
  checked: '2026-11-21'
  detail: Provider documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after exhaustive probing.
  evidence:
  - status: 200
    url: https://postgate-ai.com/mcp-server-exchange
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Postgate AI provides an on‑premises AI assistant platform for Microsoft Exchange Server, enabling users to interact with Claude, ChatGPT, Gemini, Perplexity, Mistral Vibe and other AI assistants directly from Outlook. The solution is available as a fully managed service in Germany or self‑hosted, offering per‑user permissions, encrypted vaults, GDPR compliance, and integration via the open MCP standard. It targets enterprise customers seeking AI‑enhanced email, calendar, and task automation without moving data to the cloud.
image: https://postgate-ai.com/og-en.png
layout: provider
modified: '2026-11-21'
name: Postgate AI
nav: Providers
network: true
overview: 'Postgate AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Email, Enterprise, On-Premises, and Microsoft.


  Postgate AI''s developer surface includes documentation, API reference, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Postgate AI Plans Pricing
  plan_count: 1
  slug: postgate-ai-com-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 26.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.81
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postgate AI Domain Security
  slug: postgate-ai-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Postgate AI Vulnerability Disclosure
  slug: postgate-ai-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Postgate AI Trust Center
  slug: postgate-ai-com-trust-center
  summary_line: GDPR
slug: postgate-ai-com
tags:
- Artificial Intelligence
- Email
- Enterprise
- On-Premises
- Microsoft
website: https://postgate-ai.com/
---
