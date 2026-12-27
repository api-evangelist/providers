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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 110
  human_in_the_loop: 2
  name: Authenticate Agentic Access
  operation_count: 134
  slug: authenticate-agentic-access
  summary_line: 134 operations · 110 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-v3.authenticating.com
  baseurl_source: declared
  description: The Methods API from Authenticate — 76 operation(s) for methods.
  name: Authenticate Methods API
  slug: authenticate-methods-api
- baseURL: https://api-v3.authenticating.com
  baseurl_source: declared
  description: The Mock APIs API from Authenticate — 56 operation(s) for mock apis.
  name: Authenticate Mock APIs API
  slug: authenticate-mock-apis-api
- baseURL: https://api-v3.authenticating.com
  baseurl_source: declared
  description: The Webhooks API from Authenticate — 1 operation(s) for webhooks.
  name: Authenticate Webhooks API
  slug: authenticate-webhooks-api
artifact_total: 8
asyncapis:
- description: ''
  name: Authenticate Webhooks
  slug: authenticate-webhooks
common:
- group: other
  href: https://artifacts.apis.io/authenticate/capabilities/authenticate-capability-edges.yml
  title: Authenticate Business Capability Map
  type: CapabilityMap
  url: capabilities/authenticate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/authenticate/agentic-access/authenticate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/authenticate-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/authenticate/rules/authenticate-rules.yml
  title: ''
  type: Spectral
  url: rules/authenticate-rules.yml
- group: design
  href: https://artifacts.apis.io/authenticate/vocabulary/authenticate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/authenticate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/authenticate/asyncapi/authenticate-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/authenticate-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/authenticate/changelog/authenticate-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/authenticate-changelog.yml
- group: auth
  href: https://artifacts.apis.io/authenticate/authentication/authenticate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/authenticate-authentication.yml
- group: design
  href: https://artifacts.apis.io/authenticate/errors/authenticate-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/authenticate-problem-types.yml
- group: design
  href: https://artifacts.apis.io/authenticate/conformance/authenticate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/authenticate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/authenticate/llms/authenticate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/authenticate-llms.txt
- group: other
  href: https://artifacts.apis.io/authenticate/hosts/authenticate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/authenticate-hosts.yml
- group: other
  href: https://artifacts.apis.io/authenticate/vendors/authenticate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/authenticate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://authenticate.com/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://authenticate.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://info.authenticate.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://authenticate.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://authenticate.com/resources/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.authenticate.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.authenticate.com/docs/medalliontm
- group: docs
  title: ''
  type: Documentation
  url: https://docs.authenticate.com/
- group: auth
  href: https://artifacts.apis.io/authenticate/security/authenticate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/authenticate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://authenticate.com/
created: '2026-11-09'
description: Authenticate provides a verification platform offering Knowledge Based Authentication, Photo ID & Passport Verification, Age, Employment, Education & Criminal Background Checks, MVR & DMV Records, Email, SMS, FEIN & SSN Verification. Their services enable businesses to securely confirm identity and compliance across a wide range of use cases, integrating via APIs and SDKs for seamless automation.
image: https://cdn.authenticating.com/public/website/logos/authenticate-main-open-graph-image.png
layout: provider
modified: '2026-11-09'
name: Authenticate
nav: Providers
network: true
overview: 'Authenticate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Methods API, Mock APIs API, and Webhooks API. Tagged areas include Company, Identity Verification, KBA, and Background Checks.


  The Authenticate catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Authenticate''s developer surface includes changelog, authentication, engineering blog, API reference, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Authenticate API Rules
  rule_count: 40
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 6
  slug: authenticate-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 39.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.65
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 60.4
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 45.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/authenticate/authenticate-2026-12-08T193334.png
security:
- kind: authentication
  name: Authenticate Authentication
  slug: authenticate-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Authenticate Domain Security
  slug: authenticate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: authenticate
tags:
- Company
- Identity Verification
- KBA
- Background Checks
website: https://authenticate.com/
---
