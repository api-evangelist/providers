---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
api_count: 1
apis:
- description: Skool's only official programmatic surface. This is a Zapier-mediated automation integration, not a public REST API. It is available on the paid Pro plan only (not Hobby) and is enabled via a per-grou
  name: Skool Zapier Integration
  provenance: unpublished
  slug: skool-zapier-integration
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/skool/hosts/skool-hosts.yml
  title: ''
  type: Hosts
  url: hosts/skool-hosts.yml
- group: build
  href: https://artifacts.apis.io/skool/integrations/skool-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/skool-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/skool/vendors/skool-vendors.yml
  title: ''
  type: Vendors
  url: vendors/skool-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.skool.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.skool.com/article/78-how-to-setup-skool-subscriptions
- group: auth
  href: https://artifacts.apis.io/skool/security/skool-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skool-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/skool
- group: company
  title: ''
  type: Website
  url: https://www.skool.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.skool.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skool.com/legal?t=privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skool.com/legal?t=terms
- group: commercial
  href: https://artifacts.apis.io/skool/plans/skool-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skool-plans-pricing.yml
coverage:
  checked: '2026-12-11'
  detail: Main website returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 202
    url: https://www.skool.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-05'
description: 'Skool is an all-in-one community platform that combines discussion communities, online courses, live calls, and gamification in a single product, founded by Sam Ovens and popularized in partnership with Alex Hormozi. As of this review, Skool does NOT publish an official public or partner developer REST API. The only official programmatic surface is a Zapier integration, gated to the paid Pro plan, that exposes a small set of triggers and actions via a per-group API key used solely to link a Skool group to Zapier - it is not a general-purpose developer API. All broader "Skool API" offerings found in the wild (Apify actors, docs.skoolapi.com, reverse-engineered clients, Chrome extensions) are unofficial third-party tools built on Skool''s undocumented internal endpoints and are not endorsed or supported by Skool. This catalog entry is an honest gated stub: no public API surface is modeled because none is documented.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skool.png
layout: provider
modified: '2026-07-05'
name: Skool
nav: Providers
network: true
overview: 'Skool publishes no API. The 1 entry listed on the [APIs.io](https://apis.io/) network are product areas recorded for completeness, each marked as not an API. Tagged areas include Community, Courses, E-Learning, Membership, and Creator Economy.


  Skool''s developer surface includes support, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Skool Plans Pricing
  plan_count: 2
  slug: skool-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skool/skool-2026-09-02T155737.png
security:
- kind: domain-security
  name: Skool Domain Security
  slug: skool-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skool
tags:
- Community
- Courses
- E-Learning
- Membership
- Creator Economy
website: https://www.skool.com
---
