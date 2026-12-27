---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Provides RESTful APIs for merchant onboarding, payments, disputes, and reporting as documented in the developer portal.
  name: Xplor Pay API
  slug: xplor-pay-api-2
- description: 'Xplor Pay API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Xplor Pay API
  slug: xplor-pay-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/xplor-pay/rules/xplor-pay-rules.yml
  title: ''
  type: Spectral
  url: rules/xplor-pay-rules.yml
- group: design
  href: https://artifacts.apis.io/xplor-pay/vocabulary/xplor-pay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xplor-pay-vocabulary.yml
- group: start
  href: https://artifacts.apis.io/xplor-pay/sandbox/xplor-pay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/xplor-pay-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/xplor-pay/authentication/xplor-pay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xplor-pay-authentication.yml
- group: design
  href: https://artifacts.apis.io/xplor-pay/conformance/xplor-pay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xplor-pay-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xplor-pay/llms/xplor-pay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xplor-pay-llms.txt
- group: agent
  href: https://artifacts.apis.io/xplor-pay/well-known/xplor-pay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xplor-pay-well-known.yml
- group: other
  href: https://artifacts.apis.io/xplor-pay/hosts/xplor-pay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xplor-pay-hosts.yml
- group: other
  href: https://artifacts.apis.io/xplor-pay/vendors/xplor-pay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xplor-pay-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://xplorpay.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xplor-pay
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.xplorpay.com/knowledge-base/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://xplorpay.com/blog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.xplorpay.com\
- group: auth
  href: https://artifacts.apis.io/xplor-pay/security/xplor-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xplor-pay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xplorpay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xplorpay.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.xplorpay.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://xplorpay.com/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://support.xplorpay.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clearent.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xplortechnologies.com/privacy-notice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xplortechnologies.com/terms-use/
coverage:
  checked: '2026-11-16'
  detail: Documentation is provided as HTML pages without a downloadable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://docs.xplorpay.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Xplor Pay, formerly Clearent, is a PCI DSS Level 1 payment facilitator and a registered payment service provider with Visa and Mastercard. Based in Atlanta, GA, the company serves over 800 partners and 66,000 businesses, processing more than $47 billion annually. It offers embedded payments, PayFac-as-a-Service, dispute management, reporting, and a suite of APIs for SaaS platforms. Xplor Pay aims to accelerate growth for software providers through integrated payment solutions and low‑code capital offerings.
image: https://xplorpay.com/wp-content/uploads/sites/8/2026/05/Flex-Framework-Model.gif
layout: provider
modified: '2026-11-16'
name: Xplor Pay
nav: Providers
network: true
overview: 'Xplor Pay is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Embedded Payments, PayFac-as-a-Service, Merchant Solutions, and Vertical SaaS.


  The Xplor Pay catalog on APIs.io includes 1 Spectral governance ruleset.


  Xplor Pay''s developer surface includes sandbox, authentication, changelog, engineering blog, documentation, API reference, getting-started guide, and 16 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Xplor Pay API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: xplor-pay-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    base: 34.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.11
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 12.0
    developer_ergonomics: 58.1
    discoverability: 55.4
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.1
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Xplor Pay Authentication
  slug: xplor-pay-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Xplor Pay Domain Security
  slug: xplor-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xplor-pay
tags:
- Embedded Payments
- PayFac-as-a-Service
- Merchant Solutions
- Vertical SaaS
website: https://xplorpay.com/
---
