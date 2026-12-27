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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: AI-native browser for macOS (Apple Silicon) that turns browsing into a working surface for an embedded assistant. Surfaces contextual chat, Morning Brief, Reports, Better Meetings, Live Work, and spli
  name: Dia Browser
  slug: browser
- description: In-browser AI assistant that can answer questions across open tabs and connected apps, summarize content, and chain context across the browsing session. Exposed to end users; no documented public API.
  name: Dia Assistant
  slug: assistant
- description: User-side connections to GSuite, Slack, Notion, GitHub, and similar productivity apps, used by the Dia assistant to ground answers and build Reports. Configured per-user in the browser.
  name: Dia App Integrations
  slug: integrations
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/dia-browser/plans/dia-browser-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dia-browser-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dia-browser/rate-limits/dia-browser-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dia-browser-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dia-browser/finops/dia-browser-finops.yml
  title: ''
  type: FinOps
  url: finops/dia-browser-finops.yml
- group: auth
  href: https://artifacts.apis.io/dia-browser/security/dia-browser-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/dia-browser-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/dia-browser/security/dia-browser-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dia-browser-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dia-browser/security/dia-browser-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dia-browser-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.diabrowser.com/
- group: other
  title: ''
  type: Company
  url: https://thebrowser.company/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-browser-company
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/diabrowser
- group: other
  href: https://artifacts.apis.io/dia-browser/compliance/dia-browser-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dia-browser-compliance.yml
created: '2026-05-23'
description: Dia is The Browser Company's successor browser to Arc, positioned as an AI-native browser that integrates a chat assistant, contextual search across open tabs and connected apps (GSuite, Slack, Notion, GitHub), Morning Brief summaries, automatic Reports, Better Meetings, and Live Work integrations directly into the browsing surface. Currently available on macOS 14+ on Apple Silicon. No public developer REST API or SDK has been published; the product is consumer-facing and integrates with third parties as a user-side agent rather than via developer APIs.
finops:
- has_sources: false
  method: generated
  name: Dia (The Browser Company) Finops
  primary_unit: ''
  service_category: API
  slug: dia-browser-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dia-browser.png
layout: provider
modified: '2026-05-23'
name: Dia (The Browser Company)
nav: Providers
network: true
overview: Dia (The Browser Company) is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Browser, AI Browser, Agents, Consumer, and The Browser Company.
plans:
- name: Dia (The Browser Company) Plans Pricing
  plan_count: 1
  slug: dia-browser-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Dia (The Browser Company) Rate Limits
  slug: dia-browser-rate-limits
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 11.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.69
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 0.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dia-browser/dia-browser-2026-06-20T180005.png
security:
- kind: domain-security
  name: Dia (The Browser Company) Domain Security
  slug: dia-browser-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dia (The Browser Company) Vulnerability Disclosure
  slug: dia-browser-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Dia (The Browser Company) Trust Center
  slug: dia-browser-trust-center
  summary_line: SOC 2
slug: dia-browser
tags:
- Browser
- AI Browser
- Agents
- Consumer
- The Browser Company
website: https://www.diabrowser.com/
---
