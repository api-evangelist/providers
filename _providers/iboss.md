---
access_model:
  confidence: high
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated REST administration and reporting surface for the iboss Zero Trust SASE/SSE cloud platform, served under the /ibcloud/web path on the iboss cloud gateway hosts. Probed anonymously it ans
  name: iboss Zero Trust SSE Platform API
  slug: iboss-zero-trust-sse-platform-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/iboss/lifecycle/iboss-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/iboss-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/iboss/hosts/iboss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iboss-hosts.yml
- group: other
  href: https://artifacts.apis.io/iboss/vendors/iboss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iboss-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.iboss.com/news
- group: auth
  href: https://artifacts.apis.io/iboss/security/iboss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iboss-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iboss.com
- group: operate
  title: ''
  type: Support
  url: https://www.iboss.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.ibosscloud.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.iboss.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iboss.com
- group: company
  title: ''
  type: BlogRSS
  url: https://www.iboss.com/rss.xml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.iboss.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iboss
- group: commercial
  title: ''
  type: Pricing
  url: https://www.iboss.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.iboss.com/get-demo
- group: start
  title: ''
  type: Login
  url: https://accounts.iboss.com/ibossauth/index.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.iboss.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.iboss.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.iboss.com/ibcloud/app/cloudStatus.html
- group: auth
  title: ''
  type: Compliance
  url: https://www.iboss.com/compliance
- group: agent
  href: https://artifacts.apis.io/iboss/llms/iboss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iboss-llms.txt
- group: agent
  href: https://artifacts.apis.io/iboss/well-known/iboss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/iboss-well-known.yml
- group: auth
  href: https://artifacts.apis.io/iboss/authentication/iboss-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iboss-authentication.yml
- group: design
  href: https://artifacts.apis.io/iboss/conformance/iboss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iboss-conformance.yml
- group: design
  href: https://artifacts.apis.io/iboss/lifecycle/iboss-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/iboss-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/iboss/conventions/iboss-conventions.yml
  title: ''
  type: Conventions
  url: conventions/iboss-conventions.yml
- group: operate
  href: https://artifacts.apis.io/iboss/rate-limits/iboss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/iboss-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/iboss/plans/iboss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iboss-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/iboss/security/iboss-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/iboss-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/iboss/terms/iboss-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/iboss-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/iboss/privacy/iboss-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/iboss-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/iboss/compliance/iboss-compliance.yml
  title: ''
  type: Attestations
  url: compliance/iboss-compliance.yml
- group: other
  href: https://artifacts.apis.io/iboss/eligibility/iboss-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/iboss-eligibility.yml
coverage:
  checked: '2026-08-22'
  detail: 'iboss runs a live platform API — api.ibosscloud.com/ibcloud/web answers HTTP 401 with XSRF-TOKEN and JSESSIONID cookies and a "Server: iboss cloud" header — but publishes no contract for it: docs.iboss.com 307-redirects to a sign-in-gated app.gitbook.com space rather than a published docs site, and the 344-URL sitemap contains no /api, /developer or /reference route.'
  evidence:
  - status: 401
    url: https://api.ibosscloud.com/ibcloud/web/users
  - status: 307
    url: https://docs.iboss.com
  - status: 404
    url: https://api.ibosscloud.com/openapi.json
  - status: 200
    url: https://www.iboss.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-08-22'
description: iboss, Inc. is a Boston-headquartered cybersecurity company founded in 2003 that operates an AI-powered, cloud-native Zero Trust SASE (Secure Access Service Edge) platform used by more than 4,000 enterprise, US federal, state and local government, and K-12 education organizations. The platform consolidates Secure Web Gateway (SWG), Cloud Access Security Broker (CASB), Zero Trust Network Access (ZTNA), Data Loss Prevention (DLP), Remote Browser Isolation (RBI), SaaS Security Posture Management (SSPM), DNS security, SD-WAN and AI chat monitoring into a single containerized service in which each customer receives dedicated gateway containers rather than shared infrastructure. iboss is FedRAMP and StateRAMP authorized and holds SOC 2 Type II, FIPS 140-2, HIPAA, CJIS, FERPA and GDPR alignment. Platform administration and reporting run over an authenticated REST surface at api.ibosscloud.com/ibcloud/web, which third parties including Datadog, Axonius, Google Security Operations and
  D3 Security integrate against; iboss publishes no public OpenAPI definition, developer portal or API reference, and its documentation host redirects to a sign-in-gated GitBook space.
image: https://www.iboss.com/favicon.ico
layout: provider
modified: '2026-08-22'
name: iboss
nav: Providers
network: true
overview: 'iboss is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cybersecurity, Zero Trust, and SASE.


  iboss'' developer surface includes support, engineering blog, documentation, pricing, getting-started guide, authentication, and 27 more developer resources.'
plans:
- name: iboss Plans Pricing
  plan_count: 3
  slug: iboss-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: iboss Rate Limits
  slug: iboss-rate-limits
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 37.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 38.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/iboss/iboss-2026-09-02T145820.png
security:
- kind: authentication
  name: iboss Authentication
  slug: iboss-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: iboss Domain Security
  slug: iboss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: iboss Trust Center
  slug: iboss-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISO 27001, ISO 9001, FedRAMP Authorized, StateRAMP Authorized, CJIS, CSA STAR Level 1, CSA STAR Level 2, Cyber Essentials, CMMC 2.0, FIPS 140-2, HIPAA, FERPA, GDPR
slug: iboss
tags:
- Company
- Security
- Cybersecurity
- Zero Trust
- SASE
- Secure Web Gateway
- CASB
- ZTNA
- Data Loss Prevention
- Network Security
- Cloud Security
- Compliance
website: https://www.iboss.com
---
