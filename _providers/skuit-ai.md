---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    mcp_registry_listing: listed
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for building validated Bills of Materials for networking equipment.
  name: SKUit API
  slug: skuit-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/skuit-ai/security/skuit-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/skuit-ai-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/skuit-ai/llms/skuit-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skuit-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/skuit-ai/mcp/skuit-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skuit-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/skuit-ai/well-known/skuit-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skuit-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/skuit-ai/well-known/skuit-ai-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/skuit-ai-mcp-security.txt
- group: agent
  href: https://artifacts.apis.io/skuit-ai/well-known/skuit-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skuit-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/skuit-ai/hosts/skuit-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skuit-ai-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://skuit.ai/guides/cisco-switch-bom
- group: auth
  href: https://artifacts.apis.io/skuit-ai/security/skuit-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skuit-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skuit-ai/security/skuit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skuit-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://skuit.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://skuit.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skuit.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skuit.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://skuit.ai/help/contact
- group: start
  title: ''
  type: GettingStarted
  url: https://skuit.ai/demo
- group: start
  title: ''
  type: SignUp
  url: https://skuit.ai/register
- group: start
  title: ''
  type: Login
  url: https://skuit.ai/login
- group: commercial
  href: https://artifacts.apis.io/skuit-ai/terms/skuit-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skuit-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skuit-ai/privacy/skuit-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skuit-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skuit-ai/eligibility/skuit-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skuit-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skuit-ai/ai-preferences/skuit-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skuit-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skuit-ai/data-license/skuit-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skuit-ai-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Provider documentation pages are rendered via JavaScript and contain no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://skuit.ai/guides/cisco-switch-bom
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: SKUit provides instant, validated Bills of Materials (BOMs) for networking equipment such as switches, routers, transceivers, licences and power. Users describe their deployment—data center, campus, edge, or telco—and the platform assembles the right parts, leveraging expert‑reviewed knowledge and AI‑driven workflows. It supports major vendors including Cisco, Arista, Juniper and more, delivering accurate BOMs in minutes rather than days.
image: https://skuit.ai/og/skuit-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at skuit.ai.
  name: skuit-ai MCP Server
  slug: skuit-ai-mcp-yml
modified: '2026-10-30'
name: skuit-ai
nav: Providers
network: true
overview: 'skuit-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Networking, BOM, Artificial Intelligence, Automation, and Cloud.


  skuit-ai''s developer surface includes documentation, pricing, support, getting-started guide, signup flow, and 18 more developer resources.'
plans:
- name: skuit-ai Plans Pricing
  plan_count: 0
  slug: skuit-ai-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: skuit-ai Rate Limits
  slug: skuit-ai-rate-limits
score:
  band: emerging
  composite: 25.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 24.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.66
  coverage:
    artifact_dirs: 26
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.7
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skuit-ai/skuit-ai-2026-11-03T143309.png
security:
- kind: authentication
  name: skuit-ai Authentication
  slug: skuit-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: skuit-ai Domain Security
  slug: skuit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: skuit-ai Vulnerability Disclosure
  slug: skuit-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: skuit-ai
tags:
- Networking
- BOM
- Artificial Intelligence
- Automation
- Cloud
website: https://skuit.ai/
---
