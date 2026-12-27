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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/seedtag/llms/seedtag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seedtag-llms.txt
- group: agent
  href: https://artifacts.apis.io/seedtag/well-known/seedtag-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seedtag-well-known.yml
- group: other
  href: https://artifacts.apis.io/seedtag/hosts/seedtag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seedtag-hosts.yml
- group: other
  href: https://artifacts.apis.io/seedtag/vendors/seedtag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seedtag-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.seedtag.com/legal-notice
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.seedtag.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.seedtag.com/team/alvaro-sola
- group: company
  title: ''
  type: Blog
  url: https://www.seedtag.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seedtag
- group: auth
  href: https://artifacts.apis.io/seedtag/security/seedtag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seedtag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.seedtag.com
- group: commercial
  href: https://artifacts.apis.io/seedtag/terms/seedtag-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/seedtag-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/seedtag/privacy/seedtag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/seedtag-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/seedtag/eligibility/seedtag-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/seedtag-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/seedtag/ai-preferences/seedtag-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/seedtag-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/seedtag/data-license/seedtag-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/seedtag-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://press.seedtag.com/mcp
  - status: 200
    url: https://www.seedtag.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Seedtag provides AI‑driven contextual advertising solutions that translate consumer thought into ad actions. It offers a Neuro‑Contextual platform for advertisers and publishers to run full‑funnel campaigns across the open web, display, video (OLV) and connected TV, aiming to connect with audiences through interest, emotion and intent.
image: https://cdn.prod.website-files.com/6952bdb253f199cf358fade0/6970f5cc9614cfeddc707591_OpenGraph%20(1200x630).png
layout: provider
modified: '2026-10-21'
name: Seedtag
nav: Providers
network: true
overview: 'Seedtag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Contextual Advertising, AdTech, Displays, Video, and Publishers.


  Seedtag''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/seedtag/seedtag-2026-11-03T142949.png
security:
- kind: domain-security
  name: Seedtag Domain Security
  slug: seedtag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seedtag
tags:
- Contextual Advertising
- AdTech
- Displays
- Video
- Publishers
- Advertisers
website: https://www.seedtag.com
---
