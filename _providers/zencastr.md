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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zencastr/plans/zencastr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zencastr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zencastr/conformance/zencastr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zencastr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zencastr/llms/zencastr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zencastr-llms.txt
- group: auth
  href: https://artifacts.apis.io/zencastr/well-known/zencastr-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zencastr-support-security.txt
- group: agent
  href: https://artifacts.apis.io/zencastr/well-known/zencastr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zencastr-well-known.yml
- group: other
  href: https://artifacts.apis.io/zencastr/hosts/zencastr-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zencastr-hosts.yml
- group: build
  href: https://artifacts.apis.io/zencastr/integrations/zencastr-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zencastr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zencastr/vendors/zencastr-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zencastr-vendors.yml
- group: build
  href: https://artifacts.apis.io/zencastr/packages/zencastr-packages.yml
  title: ''
  type: SDKs
  url: packages/zencastr-packages.yml
- group: build
  href: https://artifacts.apis.io/zencastr/packages/zencastr-packages.yml
  title: ''
  type: Packages
  url: packages/zencastr-packages.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.zencastr.com/
- group: auth
  href: https://artifacts.apis.io/zencastr/security/zencastr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zencastr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zencastr.com/
- group: company
  title: ''
  type: Blog
  url: https://zencastr.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://zencastr.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.zencastr.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.zencastr.com/en/collections/1051803-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zencastr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zencastr.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zencastr.com/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://zencastr.com/login
- group: start
  title: ''
  type: SignUp
  url: https://zencastr.com/signup/plan/price_1ThCaEEp649wfj6R7JTfzgro
created: '2026-12-02'
description: Zencastr is a browser- and mobile-based podcasting platform for recording high-quality remote audio and video, editing episodes (including AI-assisted editing by chat), transcription, clipping, livestreaming, and hosting and publishing podcasts to RSS and major directories, with analytics and monetization features. Its public site does not advertise a developer API or developer portal; this profile records the company's own Website, help center, blog, pricing and legal pages.
image: https://media.zencastr.com/zen_homepage_assets/homepage-og.jpg
layout: provider
modified: '2026-12-22'
name: Zencastr
nav: Providers
network: true
overview: 'Zencastr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Audio Recording, Video Recording, and Podcast Hosting.


  Zencastr''s developer surface includes documentation, engineering blog, pricing, support, getting-started guide, signup flow, and 16 more developer resources.'
plans:
- name: Zencastr Plans Pricing
  plan_count: 2
  slug: zencastr-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Zencastr Rate Limits
  slug: zencastr-rate-limits
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.79
  coverage:
    artifact_dirs: 13
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zencastr Domain Security
  slug: zencastr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zencastr
tags:
- Company
- Podcasts
- Audio Recording
- Video Recording
- Podcast Hosting
- Media
- Transcription
website: https://zencastr.com/
---
