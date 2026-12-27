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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 32.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The core Sailthru HTTPS API. All requests are GET, POST or DELETE calls to https://api.sailthru.com/<endpointName>, authenticated with api_key, an MD5 sig over the sorted parameter values, and a forma
  name: Sailthru API
  slug: sailthru-api
- description: The client-side Sailthru JavaScript tag (spm.v1.min.js, served from ak.sail-horizon.com) used for on-site behavior tracking, content-library sync, userSignUp/userSignUpConfirm calls and on-site person
  name: Sailthru JavaScript API (Personalization Engine)
  slug: sailthru-js-api
artifact_total: 11
asyncapis:
- description: ''
  name: Sailthru Postbacks Webhooks
  slug: sailthru-postbacks-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/sailthru/security/sailthru-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sailthru-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sailthru/security/sailthru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sailthru-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sailthru/security/sailthru-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sailthru-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/cheetah-vdp
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zetaglobal.com/?product=sailthru
- group: company
  title: ''
  type: Website
  url: https://www.sailthru.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://products.zetaglobal.com/sailthru/Content/developers/overview.html
- group: docs
  title: ''
  type: Documentation
  url: https://products.zetaglobal.com/sailthru/Content/LandingPage.htm
- group: docs
  title: ''
  type: APIReference
  url: https://products.zetaglobal.com/sailthru/Content/developers/api-basics/introduction.html
- group: start
  title: ''
  type: GettingStarted
  url: https://products.zetaglobal.com/sailthru/Content/developers/api-basics/technical.html
- group: operate
  title: ''
  type: Support
  url: https://zetaglobal.com/about/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://zetaglobal.com/resource-center/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sailthru
- group: start
  title: ''
  type: SignUp
  url: https://my.sailthru.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zetaglobal.com/former-marigold-now-zeta-services-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zetaglobal.com/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://products.zetaglobal.com/sailthru/Content/ReleaseNotes/releasenotes-2026.htm
- group: operate
  href: https://artifacts.apis.io/sailthru/changelog/sailthru-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sailthru-changelog.yml
- group: build
  href: https://artifacts.apis.io/sailthru/packages/sailthru-packages.yml
  title: ''
  type: Packages
  url: packages/sailthru-packages.yml
- group: build
  href: https://artifacts.apis.io/sailthru/packages/sailthru-packages.yml
  title: ''
  type: SDKs
  url: packages/sailthru-packages.yml
- group: build
  href: https://artifacts.apis.io/sailthru/cli/sailthru-cli.yml
  title: ''
  type: CLI
  url: cli/sailthru-cli.yml
- group: design
  href: https://artifacts.apis.io/sailthru/components/sailthru-components.yml
  title: ''
  type: Components
  url: components/sailthru-components.yml
- group: auth
  href: https://artifacts.apis.io/sailthru/authentication/sailthru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sailthru-authentication.yml
- group: design
  href: https://artifacts.apis.io/sailthru/conventions/sailthru-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sailthru-conventions.yml
- group: design
  href: https://artifacts.apis.io/sailthru/errors/sailthru-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/sailthru-error-codes.yml
- group: operate
  href: https://artifacts.apis.io/sailthru/rate-limits/sailthru-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sailthru-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sailthru/plans/sailthru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sailthru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sailthru/lifecycle/sailthru-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sailthru-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sailthru/conformance/sailthru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sailthru-conformance.yml
- group: design
  href: https://artifacts.apis.io/sailthru/asyncapi/sailthru-postbacks-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/sailthru-postbacks-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/sailthru/llms/sailthru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sailthru-llms.txt
- group: commercial
  href: https://artifacts.apis.io/sailthru/terms/sailthru-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sailthru-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sailthru/eligibility/sailthru-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sailthru-eligibility.yml
created: '2026-08-12'
description: Sailthru is a cross-channel relationship-marketing and personalization platform built for media, publishing, retail and e-commerce brands, unifying email, SMS, mobile push, in-app and on-site messaging around a single customer profile with predictive segmentation and 1:1 content personalization. Founded in New York in 2008, it was acquired by CM Group (later Marigold) in 2018 and became part of Zeta Global in November 2025 when Zeta bought Marigold's enterprise software business; the product is now documented as Sailthru by Zeta. Its public HTTPS API lives at api.sailthru.com and covers users, lists, content, templates, blasts (campaigns), transactional sends, triggers, purchases, events, includes, ad plans and stats, authenticated with an api_key plus an MD5 signature computed over the request parameters. It is complemented by the Zephyr template language, a JavaScript on-site personalization tag, mobile SDKs, and API postbacks (webhooks) for opt-out, hardbounce, verify and
  profile-update events.
finops:
- has_sources: true
  method: derived
  name: Sailthru Finops
  primary_unit: ''
  service_category: ''
  slug: sailthru-finops
  template: true
image: https://zetaglobal.com/wp-content/uploads/2025/12/ZetaMarigold-Landing-page-images-09-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.zetaglobal.com over HTTP.
  name: Sailthru MCP Server
  slug: sailthru
modified: '2026-08-12'
name: Sailthru
nav: Providers
network: true
overview: 'Sailthru is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email Marketing, Marketing Automation, Personalization, and Customer Data Platform.


  The Sailthru catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Sailthru''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, changelog, and 26 more developer resources.'
plans:
- name: Sailthru Plans Pricing
  plan_count: 0
  slug: sailthru-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Sailthru Rate Limits
  slug: sailthru-rate-limits
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 20.4
      score: 30.5
      weight: 0.15
    base: 48.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 29
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 41.5
    contract_governance: 4.5
    contract_quality: 39.0
    developer_ergonomics: 72.1
    discoverability: 68.3
    operational_transparency: 64.3
  previous_composite: 49.7
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sailthru/sailthru-2026-08-17T081714.png
security:
- kind: authentication
  name: Sailthru Authentication
  slug: sailthru-authentication
  summary_line: apiKey/requestSignature · 3 schemes
- kind: domain-security
  name: Sailthru Domain Security
  slug: sailthru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sailthru Vulnerability Disclosure
  slug: sailthru-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt
- kind: trust-center
  name: Sailthru Trust Center
  slug: sailthru-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, ISO/IEC 27018:2019, ISO/IEC 27701, HDS, Privacy Mark, SOX, GDPR, CCPA, HITRUST, SIG Core, CAIQ, SOC 1 Type 2
slug: sailthru
tags:
- Company
- Email Marketing
- Marketing Automation
- Personalization
- Customer Data Platform
- Transactional Email
- SMS
- Push Notifications
- Retail
- Media and Publishing
website: https://www.sailthru.com/
---
