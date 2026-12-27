---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.comcast.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.xfinity.com/ — a different registrable domain (comcast.com -> xfinity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Firebolt is Comcast's application platform for building apps that run on TVs, set-top boxes, and other connected home devices. The Firebolt SDK exposes a family of JavaScript APIs (Lifecycle, Metrics,
  name: Comcast Firebolt SDK
  slug: firebolt-sdk
- description: The Comcast Security Access Token (SAT) endpoint issues short-lived bearer tokens used to authenticate calls to Comcast partner APIs such as the Open Ingest service. Clients exchange an x-client-id an
  name: Comcast Authentication API (SAT)
  slug: authentication-api
- description: The Comcast Open Ingest endpoint accepts metadata and content asset packages from NBCUniversal media partners. Clients POST an XML payload describing assets to the Merlin ingest proxy, authenticated w
  name: Comcast Open Ingest API
  slug: open-ingest-api
artifact_total: 13
common:
- group: auth
  href: https://artifacts.apis.io/comcast/security/comcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comcast-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comcast
- group: company
  title: ''
  type: Website
  url: https://www.comcast.com
- group: docs
  title: ''
  type: DeveloperDocs
  url: https://docs.developer.comcast.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.comcast.com/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Comcast
- group: other
  title: ''
  type: OpenSource
  url: https://comcast.github.io/
- group: other
  title: ''
  type: Xfinity
  url: https://www.xfinity.com/
- group: other
  title: ''
  type: NBCUniversal
  url: https://www.nbcuniversal.com/
- group: company
  title: ''
  type: Investors
  url: https://www.cmcsa.com/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.xfinity.com/privacy/policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developers.xfinity.com/TOS.html
- group: agent
  href: https://artifacts.apis.io/comcast/llms/comcast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/comcast-llms.txt
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.developer.comcast.com/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.developer.comcast.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.developer.comcast.com/docs/firebolt-apis
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.developer.comcast.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://docs.developer.comcast.com/docs/getting-help
- group: start
  title: ''
  type: SignUp
  url: https://developer.comcast.com/portal/dashboard
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rdkcentral
- group: agent
  href: https://artifacts.apis.io/comcast/well-known/comcast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/comcast-well-known.yml
- group: build
  href: https://artifacts.apis.io/comcast/packages/comcast-packages.yml
  title: ''
  type: Packages
  url: packages/comcast-packages.yml
- group: build
  href: https://artifacts.apis.io/comcast/packages/comcast-packages.yml
  title: ''
  type: SDKs
  url: packages/comcast-packages.yml
- group: auth
  href: https://artifacts.apis.io/comcast/authentication/comcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/comcast-authentication.yml
- group: auth
  href: https://artifacts.apis.io/comcast/scopes/comcast-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/comcast-scopes.yml
- group: design
  href: https://artifacts.apis.io/comcast/conformance/comcast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/comcast-conformance.yml
- group: design
  href: https://artifacts.apis.io/comcast/conventions/comcast-conventions.yml
  title: ''
  type: Conventions
  url: conventions/comcast-conventions.yml
- group: design
  href: https://artifacts.apis.io/comcast/lifecycle/comcast-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/comcast-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/comcast/lifecycle/comcast-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/comcast-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/comcast/errors/comcast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/comcast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/comcast/data-model/comcast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/comcast-data-model.yml
- group: agent
  href: https://artifacts.apis.io/comcast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/comcast/sandbox/comcast-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/comcast-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/comcast/changelog/comcast-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/comcast-changelog.yml
- group: design
  href: https://artifacts.apis.io/comcast/components/comcast-components.yml
  title: ''
  type: Components
  url: components/comcast-components.yml
- group: commercial
  href: https://artifacts.apis.io/comcast/plans/comcast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/comcast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/comcast/rate-limits/comcast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/comcast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/comcast/finops/comcast-finops.yml
  title: ''
  type: FinOps
  url: finops/comcast-finops.yml
- group: auth
  href: https://artifacts.apis.io/comcast/security/comcast-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/comcast-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/comcast/security/comcast-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/comcast-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/comcast/terms/comcast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/comcast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/comcast/eligibility/comcast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/comcast-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/comcast/data-license/comcast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/comcast-data-license.yml
created: '2026-03-21'
description: Comcast Corporation is a global media and technology company with two primary businesses, Comcast Cable (Xfinity) and NBCUniversal, providing video, internet, voice, wireless, and entertainment services to residential and business customers. Comcast publishes a public developer program centered on the Firebolt application platform for connected TV experiences, along with authentication and content ingest endpoints used by NBCUniversal media partners. The Firebolt SDK family is used by app developers to write apps once and deploy across Xfinity X1, Xfinity Flex, Sky Q, and other Comcast set-top boxes and connected devices.
finops:
- has_sources: true
  method: generated
  name: Comcast Finops
  primary_unit: ''
  service_category: Telecommunications
  slug: comcast-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/comcast.png
layout: provider
modified: '2026-09-05'
name: Comcast
nav: Providers
network: true
overview: 'Comcast is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cable, Connected Devices, Entertainment, Internet, and Media.


  Comcast''s developer surface includes GitHub presence, privacy policy, documentation, API reference, getting-started guide, support, signup flow, and 36 more developer resources.'
plans:
- name: Comcast Plans Pricing
  plan_count: 0
  slug: comcast-plans-pricing
press:
- date: ''
  title: How Comcast Used AI and Unified Search to Transform ...
  url: https://www.coveo.com/blog/comcast-employee-experience/
- date: ''
  title: Comcast Technology Solutions' VideoAI™ Integrated with ...
  url: https://www.prnewswire.com/news-releases/comcast-technology-solutions-videoai-integrated-with-orange-logic-marketplace-for-ai-powered-management-of-video-assets-and-metadata-302448471.html
- date: ''
  title: Comcast Pushes AI to the Edge to Power the Nation's ...
  url: https://corporate.comcast.com/press/releases/comcast-pushes-ai-to-the-edge-to-power-the-nations-smartest-broadband-network
- date: ''
  title: Comcast Advertising Introduces New AI Platform to Help ...
  url: https://comcastadvertising.com/news/comcast-advertising-introduces-new-ai-platform-to-help-small-and-local-businesses-create-cost-effective-commercials-in-minutes/
- date: ''
  title: 'Comcast''s AI Strategy: Analysis of Dominance in ...'
  url: https://www.klover.ai/comcast-ai-strategy-analysis-of-dominance-in-telecommunications-and-media/
random_paper: 26
rate_limits:
- limit_count: 0
  name: Comcast Rate Limits
  slug: comcast-rate-limits
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.4
      score: 35.4
      weight: 0.15
    base: 31.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 31
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 69.2
    discoverability: 69.6
    operational_transparency: 35.7
  previous_composite: 33.3
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 35.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comcast/comcast-2026-06-20T174802.png
security:
- kind: authentication
  name: Comcast Authentication
  slug: comcast-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Comcast Domain Security
  slug: comcast-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Comcast Vulnerability Disclosure
  slug: comcast-vulnerability-disclosure
  summary_line: Bugcrowd · contact published
skill_count: 4
skills:
- name: comcast-firebolt-app-lifecycle
  slug: comcast-firebolt-app-lifecycle
  url: https://artifacts.apis.io/comcast/skills/comcast-firebolt-app-lifecycle.md
- name: comcast-firebolt-capability-grants
  slug: comcast-firebolt-capability-grants
  url: https://artifacts.apis.io/comcast/skills/comcast-firebolt-capability-grants.md
- name: comcast-firebolt-media-metrics
  slug: comcast-firebolt-media-metrics
  url: https://artifacts.apis.io/comcast/skills/comcast-firebolt-media-metrics.md
- name: comcast-open-ingest-submission
  slug: comcast-open-ingest-submission
  url: https://artifacts.apis.io/comcast/skills/comcast-open-ingest-submission.md
slug: comcast
tags:
- Cable
- Connected Devices
- Entertainment
- Internet
- Media
- Mobile
- Streaming
- Wireless
- Fortune 100
- Telecommunications
website: https://www.comcast.com
---
