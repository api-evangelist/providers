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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/perfoads-ai/security/perfoads-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/perfoads-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/perfoads-ai/conformance/perfoads-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/perfoads-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/perfoads-ai/well-known/perfoads-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perfoads-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/perfoads-ai/well-known/perfoads-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/perfoads-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/perfoads-ai/well-known/perfoads-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/perfoads-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/perfoads-ai/hosts/perfoads-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perfoads-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/perfoads-ai/vendors/perfoads-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perfoads-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perfoads.ai/privacypolicy
- group: start
  title: ''
  type: Login
  url: https://app.perfoads.ai/audit/login
- group: auth
  href: https://artifacts.apis.io/perfoads-ai/security/perfoads-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/perfoads-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/perfoads-ai/security/perfoads-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perfoads-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perfoads.ai
- group: docs
  title: ''
  type: Documentation
  url: https://perfoads.ai/mcp
coverage:
  checked: '2026-12-09'
  detail: Documentation page is a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://perfoads.ai/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-09'
description: PerfoAds provides an AI‑powered platform that audits Google Ads accounts, identifies wasted spend, and offers automated fixes after user approval. Targeted at Shopify and other e‑commerce stores, the service monitors spend spikes and conversion drops, delivering daily alerts and actionable recommendations. Pricing starts at $149 per Google Ads account per month.
image: https://perfoads.ai/og-image.png
layout: provider
modified: '2026-12-09'
name: PerfoAds MCP
nav: Providers
network: true
overview: 'PerfoAds MCP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Google Ads, E-Commerce, Marketing Tools, and Audit.


  PerfoAds MCP''s developer surface includes documentation and 12 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 14.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PerfoAds MCP Domain Security
  slug: perfoads-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PerfoAds MCP Vulnerability Disclosure
  slug: perfoads-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: perfoads-ai
tags:
- Google Ads
- E-Commerce
- Marketing Tools
- Audit
website: https://perfoads.ai
---
