---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Client SDK and hosted spatial audio server for embedding real-time positional voice in web and native apps. Auth is a connection JWT signed with the developer''s App Secret. The hosted server has been '
  name: High Fidelity Spatial Audio API
  slug: high-fidelity-spatial-audio-api
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.highfidelity.com/blog/rss.xml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/highfidelity/hifi-spatial-audio-js/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/highfidelity/hifi-spatial-audio-js/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/highfidelity/hifi-spatial-audio-js/blob/main/LICENSE
- group: build
  href: https://artifacts.apis.io/high-fidelity/packages/high-fidelity-packages.yml
  title: ''
  type: Packages
  url: packages/high-fidelity-packages.yml
- group: build
  href: https://artifacts.apis.io/high-fidelity/packages/high-fidelity-packages.yml
  title: ''
  type: SDKs
  url: packages/high-fidelity-packages.yml
- group: auth
  href: https://artifacts.apis.io/high-fidelity/authentication/high-fidelity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/high-fidelity-authentication.yml
- group: design
  href: https://artifacts.apis.io/high-fidelity/lifecycle/high-fidelity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/high-fidelity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/high-fidelity/changelog/high-fidelity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/high-fidelity-changelog.yml
- group: auth
  href: https://artifacts.apis.io/high-fidelity/security/high-fidelity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/high-fidelity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/high-fidelity/llms/high-fidelity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/high-fidelity-llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://www.highfidelity.com/api/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/highfidelity
- group: company
  title: ''
  type: Blog
  url: https://www.highfidelity.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.highfidelity.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.highfidelity.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.highfidelity.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.highfidelity.com/privacy
- group: company
  title: ''
  type: Website
  url: https://www.highfidelity.com
- group: commercial
  href: https://artifacts.apis.io/high-fidelity/terms/high-fidelity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/high-fidelity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/high-fidelity/privacy/high-fidelity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/high-fidelity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/high-fidelity/eligibility/high-fidelity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/high-fidelity-eligibility.yml
created: '2026-07-17'
description: High Fidelity provides live spatial audio technology for apps and games. Its Spatial Audio Client Library (hifi-spatial-audio, MIT) lets developers embed realistic positional voice — 3D azimuth/distance transforms, nearfield "whisper" audio, noise reduction, and many simultaneous speakers over the Opus codec — into web and native applications, and previously connected them to a hosted Spatial Audio API server via signed connection JWTs. Apps including Clubhouse, Hubbub, Breakroom, and Soundstage used the technology. The hosted API service has since been discontinued; the SDK remains open source, and the company's active product is Quad, a spatial social platform that recreates physical meeting spaces. High Fidelity was founded by Philip Rosedale and is a portfolio company of GV.
image: https://raw.githubusercontent.com/highfidelity/hifi-spatial-audio-js/main/utilities/spatialAudioLogo.svg
layout: provider
modified: '2026-10-06'
name: High Fidelity
nav: Providers
network: true
overview: 'High Fidelity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Spatial Audio, Audio, and Voice.


  High Fidelity''s developer surface includes authentication, changelog, getting-started guide, engineering blog, support, pricing, and 16 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    - against: base
      contribution: 0.12
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 23.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.06
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 19.0
  open_source:
    applies: true
    score: 25.0
  previous_composite: 24.1
  provenance: null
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
screenshot: https://apis.io/screenshots/high-fidelity/high-fidelity-2026-07-25T221150.png
security:
- kind: authentication
  name: High Fidelity Authentication
  slug: high-fidelity-authentication
  summary_line: jwt · 1 scheme
- kind: domain-security
  name: High Fidelity Domain Security
  slug: high-fidelity-domain-security
  summary_line: TLSv1.3 · DMARC
slug: high-fidelity
tags:
- Company
- Consumer
- Spatial Audio
- Audio
- Voice
- WebRTC
- SDK
- Real-Time Communication
- Gaming
website: https://www.highfidelity.com
---
