---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 20.1
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: The EoX API returns Cisco end-of-life and end-of-support milestones for hardware and software, queried by product ID, serial number, software release string, or a date range across all products. It is
  name: Cisco EoX API
  slug: cisco-eox-api
- description: 'The Serial Number to Information (SN2INFO) API translates Cisco device serial numbers and instance numbers into entitlement facts: coverage status, coverage summary with contract and warranty dates, o'
  name: Cisco Serial Number to Information API
  slug: cisco-serial-number-to-information-api
- description: The Product Information API returns Cisco product attributes for a set of serial numbers or product identifiers, including the MDF product-hierarchy identifiers that the Software Suggestion and Bug AP
  name: Cisco Product Information API
  slug: cisco-product-information-api
- description: The Software Suggestion API returns the software release Cisco recommends for a product, chosen on stability, longevity and adoption rate, along with the available images and compatibility against a c
  name: Cisco Software Suggestion API
  slug: cisco-software-suggestion-api
- description: 'The Bug API exposes the Cisco defect database: lookup by bug ID, by base product ID with or without a software release, by product series or product name against affected or fixed-in releases, and fre'
  name: Cisco Bug API
  slug: cisco-bug-api
- description: 'The Case API returns Cisco TAC support case information — a summary or full detail for specific case IDs, or an aggregate view of cases by contract ID or by up to ten Cisco.com user IDs within a date '
  name: Cisco Case API
  slug: cisco-case-api
- description: The Automated Software Distribution API provides software release and image metadata for a device, MD5 checksums, and signed download URLs, and it electronically signs the K9 cryptographic-software an
  name: Cisco Automated Software Distribution API
  slug: cisco-automated-software-distribution-api
- description: The Service Order Return API returns Return Material Authorization (RMA) information — detail for a specific RMA number, or every RMA raised by a Cisco.com user within a date range. It is the machine-
  name: Cisco Service Order Return (RMA) API
  slug: cisco-service-order-return-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/errors/cisco-support-apis-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-support-apis-error-codes.yml
- group: start
  href: https://artifacts.apis.io/cisco-support-apis/sandbox/cisco-support-apis-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cisco-support-apis-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/security/cisco-support-apis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cisco-support-apis-trust-center.yml
- group: other
  href: https://artifacts.apis.io/cisco-support-apis/hosts/cisco-support-apis-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cisco-support-apis-hosts.yml
- group: other
  href: https://artifacts.apis.io/cisco-support-apis/vendors/cisco-support-apis-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cisco-support-apis-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://developer.cisco.com/site/support-apis/
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/security/cisco-support-apis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cisco-support-apis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/security/cisco-support-apis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cisco-support-apis-domain-security.yml
- group: other
  title: Cisco
  type: ParentCompany
  url: https://apis.io/providers/cisco/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.cisco.com/docs/support-apis/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cisco.com/docs/support-apis/
- group: start
  title: Cisco Support APIs developer site
  type: Portal
  url: https://developer.cisco.com/site/support-apis/
- group: start
  title: User onboarding process
  type: GettingStarted
  url: https://developer.cisco.com/docs/support-apis/user-onboarding-process/
- group: operate
  title: Developer Support
  type: Support
  url: https://developer.cisco.com/docs/support-apis/developer-support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CiscoDevNet
- group: start
  title: Cisco API Console — register an application and obtain credentials
  type: Login
  url: https://apiconsole.cisco.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cisco.com/c/en/us/about/legal/terms-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cisco.com/c/en/us/about/legal/privacy-full.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cisco.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.cisco.com/docs/support-apis/api-changelog/
- group: build
  title: Support APIs - DevNet (first-party Postman collection)
  type: Postman
  url: https://github.com/CiscoDevNet/Cisco_Support_API_Postman
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustportal.cisco.com/c/r/ctp/trust-portal.html
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/security/cisco-support-apis-vulnerability-disclosure.yml
  title: Cisco PSIRT vulnerability disclosure policy
  type: Security
  url: security/cisco-support-apis-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/cisco-support-apis/well-known/cisco-support-apis-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cisco-support-apis-well-known.yml
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/well-known/cisco-support-apis-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cisco-support-apis-security.txt
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/authentication/cisco-support-apis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cisco-support-apis-authentication.yml
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/errors/cisco-support-apis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cisco-support-apis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/conventions/cisco-support-apis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cisco-support-apis-conventions.yml
- group: operate
  href: https://artifacts.apis.io/cisco-support-apis/rate-limits/cisco-support-apis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cisco-support-apis-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-support-apis/plans/cisco-support-apis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cisco-support-apis-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cisco-support-apis/changelog/cisco-support-apis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cisco-support-apis-changelog.yml
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/lifecycle/cisco-support-apis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cisco-support-apis-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/conformance/cisco-support-apis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cisco-support-apis-conformance.yml
- group: design
  href: https://artifacts.apis.io/cisco-support-apis/data-model/cisco-support-apis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cisco-support-apis-data-model.yml
- group: agent
  href: https://artifacts.apis.io/cisco-support-apis/llms/cisco-support-apis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cisco-support-apis-llms.txt
- group: build
  href: https://artifacts.apis.io/cisco-support-apis/postman/cisco-support-apis-postman.yml
  title: ''
  type: PostmanCollection
  url: postman/cisco-support-apis-postman.yml
- group: other
  href: https://artifacts.apis.io/cisco-support-apis/contracts/cisco-support-apis-published-contracts.yml
  title: Published but credential-gated WADL + Swagger contracts
  type: x-ContractAvailability
  url: contracts/cisco-support-apis-published-contracts.yml
- group: start
  href: https://artifacts.apis.io/cisco-support-apis/sandbox/cisco-support-apis-sandbox.yml
  title: No sandbox published; the only try-it console is behind the API Console sign-in (403).
  type: x-SandboxAbsence
  url: sandbox/cisco-support-apis-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/cisco-support-apis/security/cisco-support-apis-trust-center.yml
  title: ''
  type: x-TrustCenterProbe
  url: security/cisco-support-apis-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-support-apis/terms/cisco-support-apis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cisco-support-apis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cisco-support-apis/privacy/cisco-support-apis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cisco-support-apis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cisco-support-apis/eligibility/cisco-support-apis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cisco-support-apis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cisco-support-apis/ai-preferences/cisco-support-apis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cisco-support-apis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cisco-support-apis/data-license/cisco-support-apis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cisco-support-apis-data-license.yml
created: '2026-08-19'
description: 'The Cisco Support APIs are the machine-readable side of Cisco''s TAC and lifecycle operations: EoX for end-of-life milestones, Serial Number to Information for entitlement and coverage, Product Information, Software Suggestion, Bug, Case, Automated Software Distribution, and Service Order Return. They are the APIs that let an enterprise reconcile its Cisco estate against support status programmatically, and are documented on Cisco DevNet behind a Smart Net Total Care or partner entitlement.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cisco.png
layout: provider
modified: '2026-11-25'
name: Cisco Support APIs
nav: Providers
network: true
overview: 'Cisco Support APIs is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Support, Lifecycle, Asset Management, Entitlements, and Enterprise.


  Cisco Support APIs'' developer surface includes sandbox, documentation, API reference, developer portal, getting-started guide, support, changelog, and 37 more developer resources.'
plans:
- name: Cisco Support APIs Plans Pricing
  plan_count: 0
  slug: cisco-support-apis-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 3
  name: Cisco Support APIs Rate Limits
  slug: cisco-support-apis-rate-limits
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 40.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.72
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 78.6
    operational_transparency: 71.4
  previous_composite: 43.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cisco-support-apis/cisco-support-apis-2026-09-02T145048.png
security:
- kind: authentication
  name: Cisco Support APIs Authentication
  slug: cisco-support-apis-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Cisco Support APIs Domain Security
  slug: cisco-support-apis-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Cisco Support APIs Vulnerability Disclosure
  slug: cisco-support-apis-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Cisco Support APIs Trust Center
  slug: cisco-support-apis-trust-center
  summary_line: trust center published
slug: cisco-support-apis
tags:
- Support
- Lifecycle
- Asset Management
- Entitlements
- Enterprise
- Networking
- End of Life
- Defects
- Case Management
- Software Distribution
- RMA
- Smart Net Total Care
website: https://developer.cisco.com/site/support-apis/
---
