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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/viddler-com/plans/viddler-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viddler-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/viddler-com/llms/viddler-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/viddler-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/viddler-com/well-known/viddler-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viddler-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/viddler-com/hosts/viddler-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viddler-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/viddler-com/vendors/viddler-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viddler-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/viddler-com/packages/viddler-com-packages.yml
  title: ''
  type: SDKs
  url: packages/viddler-com-packages.yml
- group: build
  href: https://artifacts.apis.io/viddler-com/packages/viddler-com-packages.yml
  title: ''
  type: Packages
  url: packages/viddler-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://viddler.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://viddler.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://viddler.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://viddler.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/viddler
- group: auth
  href: https://artifacts.apis.io/viddler-com/security/viddler-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viddler-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://viddler.com/
coverage:
  checked: '2026-11-28'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: DNS error
    url: https://api.viddler.com
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Viddler provides simple, private, ad‑free video hosting for businesses. Users can drag‑and‑drop videos, embed them on websites, apps, or help centers, and view detailed analytics on who watched. The platform offers unlisted links, password‑protected videos, and reporting without requiring verified identities, making it suitable for secure internal communications and marketing content.
image: https://viddler.com/og-image.png
layout: provider
modified: '2026-11-28'
name: Viddler
nav: Providers
network: true
overview: 'Viddler is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Hosting, Software-as-a-Service, Private, and Analytics.


  Viddler''s developer surface includes pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Viddler Plans Pricing
  plan_count: 5
  slug: viddler-com-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 18.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.42
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viddler Domain Security
  slug: viddler-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: viddler-com
tags:
- Company
- Video Hosting
- Software-as-a-Service
- Private
- Analytics
website: https://viddler.com/
---
