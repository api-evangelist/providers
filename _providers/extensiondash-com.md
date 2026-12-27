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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/extensiondash-com/plans/extensiondash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extensiondash-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/extensiondash-com/llms/extensiondash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extensiondash-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/extensiondash-com/well-known/extensiondash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extensiondash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/extensiondash-com/hosts/extensiondash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extensiondash-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extensiondash.com/terms
- group: operate
  title: ''
  type: Support
  url: https://extensiondash.com/support
- group: start
  title: ''
  type: SignUp
  url: https://extensiondash.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extensiondash.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://extensiondash.com/pricing
- group: auth
  href: https://artifacts.apis.io/extensiondash-com/security/extensiondash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extensiondash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extensiondash.com/
coverage:
  checked: '2026-11-07'
  detail: No public machine‑readable API specification (OpenAPI/AsyncAPI/GraphQL) was found on the provider's site.
  evidence:
  - status: 200
    url: https://extensiondash.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: ExtensionDash provides a searchable catalog of Chrome and Firefox browser extensions, offering SEO insights, keyword rank tracking across languages, and competitive analysis. Users can explore extension metadata, monitor performance, and integrate the service with AI agents via the MCP platform. The site serves as a hub for extension discovery and market intelligence, aiming to help developers and marketers understand extension trends and improve visibility.
image: https://extensiondash.com/og.png
layout: provider
modified: '2026-11-07'
name: ExtensionDash
nav: Providers
network: true
overview: 'ExtensionDash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Browser Extension, Market Intelligence, AI Integration, and Analytics.


  ExtensionDash''s developer surface includes support, signup flow, pricing, and 8 more developer resources.'
plans:
- name: ExtensionDash Plans Pricing
  plan_count: 2
  slug: extensiondash-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ExtensionDash Domain Security
  slug: extensiondash-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: extensiondash-com
tags:
- SEO
- Browser Extension
- Market Intelligence
- AI Integration
- Analytics
website: https://extensiondash.com/
---
