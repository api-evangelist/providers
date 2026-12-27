---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    delegated_identity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: The foundational API layer of the Bloomberg Platform providing real-time, reference, and historical data access through a socket-based protocol with SDKs for multiple programming languages.
  name: Bloomberg Open API (BLPAPI)
  slug: blpapi
- description: Cloud-native connectivity to Bloomberg data enabling access from AWS, Azure, and Google Cloud environments without on-premises Bloomberg infrastructure.
  name: Bloomberg Cloud Connect
  slug: bloomberg-cloud-api
- description: Authentication and authorization services for the Bloomberg Platform providing entitlement management, user authentication, and access control for Bloomberg data and applications.
  name: Bloomberg Identity and Access Management
  slug: bloomberg-identity-api
artifact_total: 18
common:
- group: auth
  title: ''
  type: Security
  url: https://www.bloomberg.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/bloomberg-platform/well-known/bloomberg-platform-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-platform-security.txt
- group: auth
  href: https://artifacts.apis.io/bloomberg-platform/well-known/bloomberg-platform-bloomberg-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bloomberg-platform-bloomberg-security.txt
- group: agent
  href: https://artifacts.apis.io/bloomberg-platform/well-known/bloomberg-platform-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bloomberg-platform-well-known.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-platform/hosts/bloomberg-platform-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomberg-platform-hosts.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-platform/vendors/bloomberg-platform-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bloomberg-platform-vendors.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-platform/packages/bloomberg-platform-packages.yml
  title: ''
  type: SDKs
  url: packages/bloomberg-platform-packages.yml
- group: build
  href: https://artifacts.apis.io/bloomberg-platform/packages/bloomberg-platform-packages.yml
  title: ''
  type: Packages
  url: packages/bloomberg-platform-packages.yml
- group: auth
  href: https://artifacts.apis.io/bloomberg-platform/security/bloomberg-platform-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bloomberg-platform-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-platform/plans/bloomberg-platform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomberg-platform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomberg-platform/rate-limits/bloomberg-platform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bloomberg-platform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-platform/finops/bloomberg-platform-finops.yml
  title: ''
  type: FinOps
  url: finops/bloomberg-platform-finops.yml
- group: company
  title: ''
  type: Website
  url: https://bloomberg.com
- group: other
  title: Bloomberg
  type: ParentCompany
  url: https://apis.io/providers/bloomberg/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/bloomberg/blpapi-node/issues
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/bloomberg/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/bloomberg/.github/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/bloomberg-platform/security/bloomberg-platform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomberg-platform-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.bloomberg.com/professional/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bloomberg.com/
- group: start
  title: ''
  type: SignUp
  url: https://service.blpprofessional.com/portal/product/ureg?referrer=bdev
- group: start
  title: ''
  type: Login
  url: https://developer.bloomberg.com/wisp/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bloomberg
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bloomberg.com/notices/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bloomberg.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.bloomberg.com/professional/support/
- group: commercial
  href: https://artifacts.apis.io/bloomberg-platform/terms/bloomberg-platform-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomberg-platform-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomberg-platform/eligibility/bloomberg-platform-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomberg-platform-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomberg-platform/ai-preferences/bloomberg-platform-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomberg-platform-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomberg-platform/data-license/bloomberg-platform-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomberg-platform-data-license.yml
coverage:
  checked: '2026-11-25'
  detail: developer.bloomberg.com renders only a 'Sign in to access developer resources and technical documentation for Bloomberg APIs' page (API Reference, event schemas, usage limits all behind wisp/login), and www.bloomberg.com/professional pages answer 403 to automated clients; the only public material is the BLPAPI SDK docs on bloomberg.github.io.
  evidence:
  - status: 200
    url: https://developer.bloomberg.com/
  - status: 403
    url: https://www.bloomberg.com/professional/support/api-library/
  - status: 200
    url: https://bloomberg.github.io/blpapi-docs/
  reason: customer-only-docs
  state: gated
created: '2024-01-01'
description: The Bloomberg Platform is the integrated technology infrastructure underpinning all Bloomberg professional products and services. It encompasses the data distribution network, cloud and on-premises deployment options, API connectivity layer, identity and access management, and enterprise integration capabilities that connect Bloomberg data and analytics to client systems.
features:
- description: BLPAPI socket protocol for real-time data connectivity.
  name: API Connectivity
- description: Cloud-native Bloomberg data access from major cloud platforms.
  name: Cloud Deployment
- description: B-PIPE and Server API for on-premises enterprise data integration.
  name: On-Premises Integration
- description: Enterprise authentication and entitlement management.
  name: Identity Management
- description: Redundant infrastructure for mission-critical data connectivity.
  name: High Availability
- description: Optimized data delivery for latency-sensitive trading applications.
  name: Low Latency
finops:
- has_sources: false
  method: generated
  name: Bloomberg Platform Finops
  primary_unit: request
  service_category: API
  slug: bloomberg-platform-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bloomberg-platform.png
layout: provider
modified: '2026-09-16'
name: Bloomberg Platform
nav: Providers
network: true
overview: 'Bloomberg Platform is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform, Infrastructure, Data Distribution, API Gateway, and Integration.


  Bloomberg Platform''s developer surface includes developer portal, documentation, signup flow, support, and 26 more developer resources.'
plans:
- name: Bloomberg Platform Plans Pricing
  plan_count: 3
  slug: bloomberg-platform-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 5
  name: Bloomberg Platform Rate Limits
  slug: bloomberg-platform-rate-limits
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 25.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.93
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 26.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bloomberg-platform/bloomberg-platform-2026-06-20T173451.png
security:
- kind: domain-security
  name: Bloomberg Platform Domain Security
  slug: bloomberg-platform-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Bloomberg Platform Vulnerability Disclosure
  slug: bloomberg-platform-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bloomberg-platform
tags:
- Platform
- Infrastructure
- Data Distribution
- API Gateway
- Integration
- Bloomberg
use_cases:
- description: Integrate Bloomberg data into enterprise technology stacks.
  name: Enterprise Integration
- description: Migrate Bloomberg data consumption to cloud-native architectures.
  name: Cloud Migration
- description: Build low-latency trading systems on the Bloomberg Platform.
  name: Trading Infrastructure
- description: Develop enterprise data platforms consuming Bloomberg data.
  name: Data Platform Development
website: https://bloomberg.com
---
