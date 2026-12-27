---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://oculus.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.meta.com/quest/ — a different registrable domain (oculus.com -> meta.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://oculus.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.meta.com/horizon/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.meta.com/horizon/documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.meta.com/horizon/develop/
- group: build
  title: ''
  type: SDKs
  url: https://developers.meta.com/horizon/downloads/
- group: company
  title: ''
  type: Blog
  url: https://developers.meta.com/horizon/blog/
- group: operate
  title: ''
  type: Support
  url: https://developers.meta.com/horizon/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/oculus-samples
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meta.com/legal/quest/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meta.com/legal/quest/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/oculus/security/oculus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oculus-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/oculus/terms/oculus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oculus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oculus/privacy/oculus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oculus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oculus/eligibility/oculus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oculus-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/oculus/data-license/oculus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oculus-data-license.yml
created: '2026-07-17'
description: Oculus is the virtual-reality company founded in 2012 that Kickstarter-launched the Rift headset and was backed by Spark Capital, Matrix Partners and others before Facebook acquired it in 2014 for roughly two billion dollars. The Oculus consumer brand has since been folded into Meta Quest, and the Oculus developer platform now lives as the Meta Horizon developer program at developers.meta.com/horizon. It offers the Oculus/Meta Platform SDK, the Meta Spatial SDK, OpenXR-native, Unity and Unreal engine integrations, and Immersive Web tooling for building mixed- and virtual-reality apps for Horizon OS and the Horizon Store. The oculus.com domain now redirects to Meta Quest, and developer.oculus.com redirects to the Meta Horizon developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/oculus.png
layout: provider
modified: '2026-07-20'
name: Oculus
nav: Providers
network: true
overview: 'Oculus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Reality, Augmented Reality, Mixed Reality, and Gaming.


  Oculus'' developer surface includes documentation, getting-started guide, engineering blog, support, and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 20.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.76
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 19.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/oculus/oculus-2026-08-07T185949.png
security:
- kind: domain-security
  name: Oculus Domain Security
  slug: oculus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oculus
tags:
- Company
- Virtual Reality
- Augmented Reality
- Mixed Reality
- Gaming
- Developer Platform
- SDK
- Extended Reality
- Meta
website: https://oculus.com
---
