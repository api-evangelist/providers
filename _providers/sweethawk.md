---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/sweethawk/plans/sweethawk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sweethawk-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/sweethawk/security/sweethawk-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sweethawk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sweethawk/authentication/sweethawk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sweethawk-authentication.yml
- group: design
  href: https://artifacts.apis.io/sweethawk/conformance/sweethawk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sweethawk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sweethawk/llms/sweethawk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sweethawk-llms.txt
- group: other
  href: https://artifacts.apis.io/sweethawk/hosts/sweethawk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sweethawk-hosts.yml
- group: other
  href: https://artifacts.apis.io/sweethawk/vendors/sweethawk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sweethawk-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sweethawk.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sweethawk.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.sweethawk.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sweethawk.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sweethawk.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.sweethawk.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://sweethawk.com/guides
- group: company
  title: ''
  type: Blog
  url: https://sweethawk.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://sweethawk.com/guides/how-to-automate-employee-onboarding-in-zendesk
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SweetHawk
- group: auth
  href: https://artifacts.apis.io/sweethawk/security/sweethawk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sweethawk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sweethawk/security/sweethawk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweethawk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sweethawk.com/
- group: commercial
  href: https://artifacts.apis.io/sweethawk/terms/sweethawk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweethawk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweethawk/privacy/sweethawk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweethawk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweethawk/compliance/sweethawk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sweethawk-compliance.yml
- group: other
  href: https://artifacts.apis.io/sweethawk/eligibility/sweethawk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweethawk-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://support.sweethawk.com/mcp
  - status: 200
    url: https://sweethawk.com/
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: SweetHawk offers a suite of Zendesk apps that add workflow capabilities such as multi‑step approvals, task and subticket management, scheduling, surveys, and visual ticket boards. The apps are designed for internal service desks that handle IT and HR processes, enabling teams to automate approvals, change management, onboarding, and recurring work within Zendesk. Customers include organizations that run employee service, ITSM, and HR service desks on the Zendesk platform.
layout: provider
modified: '2026-10-21'
name: Sweethawk
nav: Providers
network: true
overview: 'Sweethawk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Zendesk apps, ITSM, HR service, Employee service desk, and Workflow Automation.


  Sweethawk''s developer surface includes authentication, support, pricing, documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Sweethawk Plans Pricing
  plan_count: 26
  slug: sweethawk-plans-pricing
random_paper: 19
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.57
      facet: regulatory
      mean: 15.1
      score: 38.9
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 51.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sweethawk/sweethawk-2026-11-03T144153.png
security:
- kind: authentication
  name: Sweethawk Authentication
  slug: sweethawk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sweethawk Domain Security
  slug: sweethawk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Sweethawk Vulnerability Disclosure
  slug: sweethawk-vulnerability-disclosure
  summary_line: no policy recorded
slug: sweethawk
tags:
- Zendesk apps
- ITSM
- HR service
- Employee service desk
- Workflow Automation
- Change Management
website: https://sweethawk.com/
---
