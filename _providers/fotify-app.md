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
    agent_skills: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fotify-app/plans/fotify-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fotify-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fotify-app/llms/fotify-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fotify-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/fotify-app/well-known/fotify-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fotify-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/fotify-app/hosts/fotify-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fotify-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/fotify-app/vendors/fotify-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fotify-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://fotify.app/help/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fotify
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fotify.app/
- group: auth
  href: https://artifacts.apis.io/fotify-app/security/fotify-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fotify-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fotify.app/
- group: company
  title: ''
  type: Blog
  url: https://fotify.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://fotify.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fotify.app/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fotify.app/privacy-policy/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fotify/claude-plugin
coverage:
  checked: '2026-11-08'
  detail: Documentation pages are served as JavaScript-rendered HTML, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://fotify.app/help/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Fotify provides a live event photo sharing platform with digital RSVP invitations, AI‑powered event planning tools, and a suite of features for weddings, corporate events, birthdays, conferences, and more. Users can upload, share, and curate event photos in real time, create custom digital invitations, and engage attendees through interactive tools like song requests and AI assistants. The service aims to simplify event management and enhance guest experiences across a variety of occasions.
image: https://fotify.app/og-image-1200x630.png
layout: provider
modified: '2026-11-08'
name: Fotify
nav: Providers
network: true
overview: 'Fotify is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Photo Sharing, Event Management, Digital Invitations, and Artificial Intelligence.


  Fotify''s developer surface includes support, documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Fotify Plans Pricing
  plan_count: 4
  slug: fotify-app-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.89
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fotify-app/fotify-app-2026-12-08T210547.png
security:
- kind: domain-security
  name: Fotify Domain Security
  slug: fotify-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fotify-app
tags:
- Company
- Photo Sharing
- Event Management
- Digital Invitations
- Artificial Intelligence
website: https://fotify.app/
---
