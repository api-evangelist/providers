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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.realwear.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ari-os.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ari-os.com/device_docs/docs/Basics/intro
- group: docs
  title: WearHF Directive Reference
  type: APIReference
  url: https://developer.ari-os.com/device_docs/docs/wear-ml/embedded-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ari-os.com/ari/quickstart-web
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realwear
- group: operate
  title: ''
  type: Support
  url: https://support.realwear.com/
- group: company
  title: ''
  type: Blog
  url: https://www.realwear.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.ari-os.com/ari/privacy
- group: operate
  title: Ari Changelog
  type: ChangeLog
  url: https://developer.ari-os.com/ari/changelog
- group: operate
  href: https://artifacts.apis.io/realwear/changelog/realwear-changelog.yml
  title: Ari Changelog (artifact)
  type: ChangeLog
  url: changelog/realwear-changelog.yml
- group: agent
  href: https://artifacts.apis.io/realwear/llms/realwear-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realwear-llms.txt
- group: agent
  href: https://artifacts.apis.io/realwear/well-known/realwear-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realwear-well-known.yml
- group: auth
  href: https://artifacts.apis.io/realwear/security/realwear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realwear-domain-security.yml
- group: other
  href: https://artifacts.apis.io/realwear/privacy/realwear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realwear-privacy-policy.yml
created: '2026-07-17'
description: RealWear builds rugged, hands-free head-mounted and assisted-reality wearable computers (the Navigator series and HMT-1) for frontline and industrial workers in energy, manufacturing, field service, and utilities. Its Android-based devices are operated entirely by voice through the on-device WearHF service, which turns any Android app's touch controls into voice commands and can be tuned with WearML voice directives placed in UI metadata — so there is no separate SDK to install. RealWear now also ships Ari, a voice-first AI assistant (Ari OS and the Ari Cloud dashboard) with Microsoft connectors (Teams, Outlook email and calendar, contacts, Copilot), skills, and cross-session memory. Developers extend the platform with native Android, Unity, React Native, Cordova, Xamarin, and HTML apps plus custom Ari skills. This profile was surfaced as a Foundry Group portfolio company and enriched from RealWear's public developer surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/realwear.png
layout: provider
modified: '2026-07-21'
name: RealWear
nav: Providers
network: true
overview: 'RealWear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Wearables, Voice AI, and Augmented Reality.


  RealWear''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.63
      facet: regulatory
      mean: 17.9
      score: 7.0
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.78
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 17.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/realwear/realwear-2026-09-02T153013.png
security:
- kind: domain-security
  name: RealWear Domain Security
  slug: realwear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: realwear
tags:
- Company
- Hardware
- Wearables
- Voice AI
- Augmented Reality
- Assisted Reality
- Frontline Workers
- Industrial
- Android
- Hands-Free
website: https://www.realwear.com
---
