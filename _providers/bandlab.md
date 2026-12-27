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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bandlab/well-known/bandlab-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bandlab-well-known.yml
- group: other
  href: https://artifacts.apis.io/bandlab/hosts/bandlab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bandlab-hosts.yml
- group: other
  href: https://artifacts.apis.io/bandlab/vendors/bandlab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bandlab-vendors.yml
- group: build
  href: https://artifacts.apis.io/bandlab/packages/bandlab-packages.yml
  title: ''
  type: SDKs
  url: packages/bandlab-packages.yml
- group: build
  href: https://artifacts.apis.io/bandlab/packages/bandlab-packages.yml
  title: ''
  type: Packages
  url: packages/bandlab-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://help.bandlab.com/hc/en-us/articles/115002945153-Getting-Started-with-the-BandLab-Studio
- group: docs
  title: ''
  type: Documentation
  url: https://help.bandlab.com/
- group: auth
  href: https://artifacts.apis.io/bandlab/security/bandlab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bandlab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bandlab.com
- group: company
  title: ''
  type: Blog
  url: https://blog.bandlab.com/
- group: operate
  title: ''
  type: Support
  url: https://help.bandlab.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bandlab
- group: commercial
  title: ''
  type: TermsOfService
  url: https://blog.bandlab.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://blog.bandlab.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/bandlab/terms/bandlab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bandlab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bandlab/eligibility/bandlab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bandlab-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bandlab/ai-preferences/bandlab-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bandlab-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bandlab/data-license/bandlab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bandlab-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://help.bandlab.com/mcp
  - status: 200
    url: https://bandlab.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: BandLab is a cloud-based music creation and social platform where musicians and fans make, collaborate on, publish, and discover music. It pairs a free browser- and mobile-based digital audio workstation (Mix Editor) with a social network for creators, plus sample packs, mastering, distribution, and community features. Part of BandLab Technologies (which also owns Cakewalk/SONAR and other music brands), it is backed by Prosus Ventures. No public developer API, OpenAPI specification, or official client SDK was found during enrichment; the GitHub organization publishes only internal engineering tooling (eslint/stylelint configs, audio libraries). This profile is a company identity record awaiting a documented API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bandlab.png
layout: provider
modified: '2026-07-18'
name: BandLab
nav: Providers
network: true
overview: 'BandLab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Music, Music Production, and Audio.


  BandLab''s developer surface includes getting-started guide, documentation, engineering blog, support, and 14 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 19
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bandlab/bandlab-2026-07-25T202341.png
security:
- kind: domain-security
  name: BandLab Domain Security
  slug: bandlab-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bandlab
tags:
- Company
- Consumer
- Music
- Music Production
- Audio
- Social
- Creator Tools
- DAW
- Collaboration
website: https://bandlab.com
---
