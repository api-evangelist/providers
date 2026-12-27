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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Carrier-grade SMS API for sending and receiving A2P and P2A SMS at scale on the Rakuten Mobile network, with delivery receipts pushed to caller-configured webhooks. UTF-8 encoded, JWT-authenticated RE
  name: Rakuten CPaaS SMS / Messaging API
  slug: rakuten-cpaas-sms-api
- description: One-time PIN delivery and verification API for two-factor authentication and transaction confirmation, with SMS and Voice channel support, lifecycle operations for request / validate / resend / cancel
  name: Rakuten CPaaS Confirm (OTP) API
  slug: rakuten-cpaas-confirm-api
- description: Link shortening and analytics API for CPaaS campaigns. Supports create / retrieve / update / list / delete operations on short URLs, with JWT bearer authentication, UTC timestamps, JSON over HTTPS, an
  name: Rakuten CPaaS Short URL API
  slug: rakuten-cpaas-shorturl-api
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/rakuten-mobile/security/rakuten-mobile-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rakuten-mobile-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rakuten-mobile/security/rakuten-mobile-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rakuten-mobile-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://network.mobile.rakuten.co.jp/
- group: company
  title: ''
  type: Website
  url: https://corp.mobile.rakuten.co.jp/
- group: other
  title: ''
  type: Symphony
  url: https://symphony.rakuten.com/
- group: other
  title: ''
  type: SymworldPlatform
  url: https://symphony.rakuten.com/symworld/a-new-kind-of-operating-platform
- group: other
  title: ''
  type: OpenRAN
  url: https://symphony.rakuten.com/open-ran
- group: other
  title: ''
  type: Cloud
  url: https://symphony.rakuten.com/cloud
- group: other
  title: ''
  type: OSS
  url: https://symphony.rakuten.com/oss
- group: other
  title: ''
  type: SiteManagement
  url: https://symphony.rakuten.com/site-management
- group: other
  title: ''
  type: CPaaS
  url: https://symphony.rakuten.com/cpaas/en
- group: docs
  title: ''
  type: DeveloperDocs
  url: https://docs.cpaas.symphony.rakuten.net/
- group: start
  title: ''
  type: Portal
  url: https://portal.cpaas.symphony.rakuten.net/
- group: other
  title: ''
  type: Symworld
  url: https://symworld.rakuten.com/
- group: company
  title: ''
  type: Newsroom
  url: https://symphony.rakuten.com/newsroom
- group: company
  title: ''
  type: Blog
  url: https://symphony.rakuten.com/blog
- group: other
  title: ''
  type: ParentCompany
  url: https://global.rakuten.com/corp/
- group: company
  title: ''
  type: GroupNewsroom
  url: https://global.rakuten.com/corp/news/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rakuten-mobile/
- group: company
  title: ''
  type: LinkedInSymphony
  url: https://www.linkedin.com/company/rakuten-symphony/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@RakutenMobile
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/RakutenMobile_R
- group: company
  title: ''
  type: TwitterSymphony
  url: https://twitter.com/RakutenSymphony
created: '2026-05-25'
description: Rakuten Mobile is the Japanese mobile network operator (MNO) of Rakuten Group, headquartered in Setagaya, Tokyo, and Japan's fourth nationwide carrier alongside NTT Docomo, KDDI, and SoftBank. Commercially launched in April 2020 and surpassing 10 million subscribers in December 2025, Rakuten Mobile built and operates the world's first fully cloud-native, end-to-end virtualized mobile network on Open RAN, with 4G population coverage of 99.9% and expanding 5G plus 700 MHz Platinum Band rollout. The same engineering effort spun out into Rakuten Symphony, a B2B business that productizes the Rakuten Mobile playbook as the Symworld platform — a cloud-native operating platform for telcos covering Open RAN (CU/DU/RIC, Symware distributed unit appliance), Symworld Cloud (Kubernetes-based hyperconverged telco cloud / CNP), OSS/BSS, site management, and a marketplace of pre-integrated cloud-native network functions from 50+ vendor partners. Symphony also offers Rakuten CPaaS (carrier-grade
  SMS, Confirm/OTP, and Short URL APIs running on the Rakuten Mobile network with JWT-authenticated REST endpoints at api.cpaas.symphony.rakuten.net) and Rakuten Communications Platform (RCP) for enterprise private 5G. Public, developer-accessible APIs are concentrated in the CPaaS suite; the Symworld platform APIs themselves are TM Forum-aligned but exposed under commercial engagement rather than a public developer signup.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rakuten-mobile.png
layout: provider
modified: '2026-05-25'
name: Rakuten Mobile
nav: Providers
network: true
overview: 'Rakuten Mobile is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile Network Operator, Carrier, 5G, and 4G LTE.


  Rakuten Mobile''s developer surface includes developer portal, engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.4
      score: 12.4
      weight: 0.15
    base: 12.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.54
  coverage:
    artifact_dirs: 5
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rakuten-mobile/rakuten-mobile-2026-06-20T192543.png
security:
- kind: domain-security
  name: Rakuten Mobile Domain Security
  slug: rakuten-mobile-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rakuten Mobile Vulnerability Disclosure
  slug: rakuten-mobile-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rakuten-mobile
tags:
- Telecommunications
- Mobile Network Operator
- Carrier
- 5G
- 4G LTE
- Open RAN
- Cloud-Native
- Symworld
- Symphony
- CPaaS
- SMS
- OTP
- Short URL
- Messaging
- OSS
- BSS
- RIC
- Kubernetes
- Edge
- Private 5G
- Japan
website: https://network.mobile.rakuten.co.jp/
---
