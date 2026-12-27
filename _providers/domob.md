---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Domob's mobile ad exchange, supporting RTB, PMP, PD and PDB buying. Listed on the Domob developer platform's API docking page with a docking document updated 2025-06-13, but that document is hosted on
  name: Domob ADX
  slug: domob-adx
- baseURL: https://developer.domob.cn
  baseurl_source: declared
  description: Media revenue and delivery statistics for a publisher's ad slots.
  name: domob Reporting API
  slug: domob-reporting-api
artifact_total: 10
collections:
- collection_type: open
  name: Domob Media Data API
  slug: open-domob-media-data-api
common:
- group: other
  href: https://artifacts.apis.io/domob/overlays/domob-media-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/domob-media-data-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.domob.cn
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.domob.cn/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.domob.cn/help/techdocument.htm
- group: docs
  title: ''
  type: APIReference
  url: https://developer.domob.cn/#/doc/api
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.domob.cn/help/index.htm?t=tab0
- group: operate
  title: ''
  type: Support
  url: https://www.domob.cn/aboutUs/contact
- group: company
  title: ''
  type: Blog
  url: https://www.domob.cn/blog
- group: start
  title: ''
  type: SignUp
  url: https://developer.domob.cn/#/signup
- group: start
  title: ''
  type: Login
  url: https://developer.domob.cn/#/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Domob-SDK
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/domob-inc
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dev.domob.cn/help/rule.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.domob.cn/article?id=advertiserPlatformPrivacyPolicy
- group: build
  href: https://artifacts.apis.io/domob/packages/domob-packages.yml
  title: ''
  type: Packages
  url: packages/domob-packages.yml
- group: build
  href: https://artifacts.apis.io/domob/packages/domob-packages.yml
  title: ''
  type: SDKs
  url: packages/domob-packages.yml
- group: auth
  href: https://artifacts.apis.io/domob/authentication/domob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/domob-authentication.yml
- group: design
  href: https://artifacts.apis.io/domob/errors/domob-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/domob-problem-types.yml
- group: design
  href: https://artifacts.apis.io/domob/conventions/domob-conventions.yml
  title: ''
  type: Conventions
  url: conventions/domob-conventions.yml
- group: design
  href: https://artifacts.apis.io/domob/data-model/domob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/domob-data-model.yml
- group: design
  href: https://artifacts.apis.io/domob/lifecycle/domob-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/domob-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/domob/changelog/domob-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/domob-changelog.yml
- group: start
  href: https://artifacts.apis.io/domob/sandbox/domob-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/domob-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/domob/plans/domob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/domob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/domob/rate-limits/domob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/domob-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/domob/conformance/domob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/domob-conformance.yml
- group: agent
  href: https://artifacts.apis.io/domob/llms/domob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/domob-llms.txt
- group: agent
  href: https://artifacts.apis.io/domob/mcp/domob-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/domob-mcp.yml
- group: build
  href: https://artifacts.apis.io/domob/mcp/domob-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/domob-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/domob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/domob/security/domob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/domob-domain-security.yml
- group: other
  href: https://artifacts.apis.io/domob/privacy/domob-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/domob-privacy-policy.yml
created: '2026-07-17'
description: 'Domob (多盟) is a Beijing-based mobile intelligent marketing and advertising technology company founded in September 2010, positioned as one of China''s early smartphone advertising DSP and mobile ad-network platforms. It provides data-technology and content services spanning programmatic buying (DSP), the UGdesk user-growth platform, the BidMaster preferred buying platform, and the BlueNova traffic-monetization platform, alongside agency and short-video services partnered with ByteDance, Tencent, Kuaishou, Microsoft Advertising and Xiaohongshu. For developers and app publishers, Domob distributes first-party iOS and Android ad SDKs (banner, interstitial, splash, native and offerwall formats) plus Unity3D and Cocos2d-x game-engine plugins via its Domob-SDK and domob-inc GitHub accounts; publishers obtain a Publisher ID and Placement ID from the Domob platform to monetize apps. Its public API surface is narrow: one documented and live publisher reporting operation (the Media Data
  API on developer.domob.cn), an ad exchange at adx.domob.cn whose docking document sits behind a BlueFocus Feishu login, an undocumented "Domob Open API" gateway at open.domob.cn, and a retired Reporting API whose documentation is still published even though its host no longer resolves. No machine-readable specification is published on any host. In 2025 the Domob SDK passed CAICT dual-end (iOS/Android) security certification. This profile was surfaced as a portfolio company of Qiming Venture Partners and enriched from public sources.'
finops:
- has_sources: true
  method: derived
  name: domob Finops
  primary_unit: ''
  service_category: ''
  slug: domob-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/domob.png
layout: provider
modified: '2026-08-12'
name: domob
nav: Providers
network: true
overview: 'domob publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Reporting API, and 1 more. Tagged areas include Company, Advertising, Mobile, AdTech, and Marketing.


  The domob catalog on APIs.io includes 1 Spectral governance ruleset.


  domob''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 25 more developer resources.'
plans:
- name: domob Plans Pricing
  plan_count: 0
  slug: domob-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: domob Rate Limits
  slug: domob-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: domob API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: domob-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.43
  coverage:
    artifact_dirs: 33
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 26.6
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 68.0
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 45.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/domob/domob-2026-07-25T212250.png
security:
- kind: authentication
  name: domob Authentication
  slug: domob-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: domob Domain Security
  slug: domob-domain-security
  summary_line: TLSv1.2 · HSTS
skill_count: 1
skills:
- name: domob-media-revenue-report
  slug: domob-media-revenue-report
  url: https://artifacts.apis.io/domob/skills/domob-media-revenue-report.md
slug: domob
tags:
- Company
- Advertising
- Mobile
- AdTech
- Marketing
- SDK
- DSP
- Monetization
- Reporting
- China
website: https://www.domob.cn
---
