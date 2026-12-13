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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/dzone/security/dzone-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dzone-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dzone/security/dzone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dzone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dzone.com/
- group: company
  title: ''
  type: About
  url: https://dzone.com/pages/about
- group: other
  title: ''
  type: Contributing
  url: https://dzone.com/pages/contribute
- group: docs
  title: ''
  type: Guidelines
  url: https://dzone.com/articles/dzones-article-submission-guidelines
- group: company
  title: ''
  type: Partners
  url: https://dzone.com/pages/mvb
- group: other
  title: ''
  type: Advertising
  url: https://advertise.dzone.com/
- group: other
  title: ''
  type: Advertising
  url: https://advertise.dzone.com/solutions/
- group: other
  title: ''
  type: RSS
  url: https://dzone.com/pages/feeds
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/home
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/java
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/cloud-architecture
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/integration
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/data
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/containers
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/microservices
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/javascript
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/open-source
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/performance
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/deployment
- group: other
  title: ''
  type: RSS
  url: https://feeds.dzone.com/monitoring-and-observability
- group: docs
  title: ''
  type: Documentation
  url: https://dzone.com/refcardz
- group: docs
  title: ''
  type: Documentation
  url: https://dzone.com/guides
- group: operate
  title: ''
  type: Community
  url: https://dzone.com/writers-zone
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dzone.com/pages/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dzone.com/pages/gdpr/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dzone
description: DZone is one of the world's largest online communities and a leading publisher of knowledge resources for software engineering professionals. Founded in 1997 with roots in Javalobby, DZone reaches millions of developers each month with articles, tutorials, research guides, and Refcards covering topics including cloud architecture, Java, JavaScript, microservices, containers, data, DevOps, AI, and more.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dzone.png
layout: provider
modified: '2026-04-28'
name: DZone
nav: Providers
network: true
overview: 'DZone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Community, Media, Software Development, RSS, and Publishing.


  DZone''s developer surface includes documentation and 27 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 15.1
      score: 19.6
      weight: 0.15
    base: 12.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.93
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dzone/dzone-2026-06-20T180348.png
security:
- kind: domain-security
  name: DZone Domain Security
  slug: dzone-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DZone Vulnerability Disclosure
  slug: dzone-vulnerability-disclosure
  summary_line: no policy recorded
slug: dzone
tags:
- Developer Community
- Media
- Software Development
- RSS
- Publishing
website: https://dzone.com/
---
