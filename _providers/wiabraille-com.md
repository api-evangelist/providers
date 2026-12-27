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
- group: commercial
  href: https://artifacts.apis.io/wiabraille-com/plans/wiabraille-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wiabraille-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/wiabraille-com/llms/wiabraille-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wiabraille-com-llms.txt
- group: other
  href: https://artifacts.apis.io/wiabraille-com/hosts/wiabraille-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wiabraille-com-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://wiabraille.com/pricing.html
- group: docs
  title: ''
  type: Documentation
  url: https://api.wiabraille.com/docs/
- group: auth
  href: https://artifacts.apis.io/wiabraille-com/security/wiabraille-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wiabraille-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wiabraille.com/
coverage:
  checked: '2026-11-29'
  detail: The provider's website offers no public API documentation or developer portal.
  evidence:
  - status: 200
    url: https://wiabraille.com/
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: WIA Braille provides a free, open‑source, pronunciation‑based universal Braille conversion service. Using IPA, it transforms text from any language into a common Braille representation, supporting both 8‑dot and 6‑dot formats. The platform is MIT‑licensed, offers language‑specific quality grades, and aims to bridge the gap for languages without native Braille systems, enabling inclusive access for speakers of minority languages.
image: https://www.thekorean.today/wp-content/uploads/og-family/wiabraille.com.png
layout: provider
modified: '2026-11-28'
name: WIA Braille
nav: Providers
network: true
overview: 'WIA Braille is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Braille, Accessibility, Open Source, and IPA.


  WIA Braille''s developer surface includes pricing, documentation, and 5 more developer resources.'
plans:
- name: WIA Braille Plans Pricing
  plan_count: 1
  slug: wiabraille-com-plans-pricing
random_paper: 16
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.5
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 46.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WIA Braille Domain Security
  slug: wiabraille-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wiabraille-com
tags:
- Braille
- Accessibility
- Open Source
- IPA
website: https://wiabraille.com/
---
