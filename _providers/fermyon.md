---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - '{''url'': ''https://www.fermyon.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.akamai.com/products/akamai-functions — a different registrable domain (fermyon.com -> akamai.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Fermyon Agentic Access
  operation_count: 62
  slug: fermyon-agentic-access
  summary_line: 62 operations · 38 acting
api_count: 2
apis:
- description: Fermyon Wasm Functions is a multi-tenant, hosted, globally distributed engine for serverless functions running on Akamai Cloud. Developers author functions with the Spin Framework and deploy them to a
  name: Fermyon Wasm Functions
  slug: fermyon
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The accounts API from Fermyon — 1 operation(s) for accounts.
  name: Fermyon Accounts API
  slug: fermyon-accounts-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The apps API from Fermyon — 6 operation(s) for apps.
  name: Fermyon Apps API
  slug: fermyon-apps-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The auth-tokens API from Fermyon — 2 operation(s) for auth-tokens.
  name: Fermyon Auth Tokens API
  slug: fermyon-auth-tokens-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The channels API from Fermyon — 6 operation(s) for channels.
  name: Fermyon Channels API
  slug: fermyon-channels-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The custom-domains API from Fermyon — 1 operation(s) for custom-domains.
  name: Fermyon Custom Domains API
  slug: fermyon-custom-domains-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The device-codes API from Fermyon — 3 operation(s) for device-codes.
  name: Fermyon Device Codes API
  slug: fermyon-device-codes-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The key-value-pairs API from Fermyon — 1 operation(s) for key-value-pairs.
  name: Fermyon Key Value Pairs API
  slug: fermyon-key-value-pairs-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The key-value-stores API from Fermyon — 4 operation(s) for key-value-stores.
  name: Fermyon Key Value Stores API
  slug: fermyon-key-value-stores-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The oci API from Fermyon — 4 operation(s) for oci.
  name: Fermyon Oci API
  slug: fermyon-oci-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The payments API from Fermyon — 3 operation(s) for payments.
  name: Fermyon Payments API
  slug: fermyon-payments-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The personal-access-tokens API from Fermyon — 2 operation(s) for personal-access-tokens.
  name: Fermyon Personal Access Tokens API
  slug: fermyon-personal-access-tokens-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The revisions API from Fermyon — 1 operation(s) for revisions.
  name: Fermyon Revisions API
  slug: fermyon-revisions-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The sql-databases API from Fermyon — 5 operation(s) for sql-databases.
  name: Fermyon Sql Databases API
  slug: fermyon-sql-databases-api
- baseURL: https://cloud.fermyon.com
  baseurl_source: declared
  description: The variable-pairs API from Fermyon — 1 operation(s) for variable-pairs.
  name: Fermyon Variable Pairs API
  slug: fermyon-variable-pairs-api
artifact_total: 43
collections:
- collection_type: open
  name: Fermyon Cloud accounts API
  slug: open-fermyon-accounts-api
- collection_type: open
  name: Fermyon Cloud accounts apps API
  slug: open-fermyon-apps-api
- collection_type: open
  name: Fermyon Cloud accounts auth-tokens API
  slug: open-fermyon-auth-tokens-api
- collection_type: open
  name: Fermyon Cloud accounts channels API
  slug: open-fermyon-channels-api
- collection_type: open
  name: Fermyon Cloud accounts custom-domains API
  slug: open-fermyon-custom-domains-api
- collection_type: open
  name: Fermyon Cloud accounts device-codes API
  slug: open-fermyon-device-codes-api
- collection_type: open
  name: Fermyon Cloud accounts key-value-pairs API
  slug: open-fermyon-key-value-pairs-api
- collection_type: open
  name: Fermyon Cloud accounts key-value-stores API
  slug: open-fermyon-key-value-stores-api
- collection_type: open
  name: Fermyon Cloud accounts oci API
  slug: open-fermyon-oci-api
- collection_type: open
  name: Fermyon Cloud accounts payments API
  slug: open-fermyon-payments-api
- collection_type: open
  name: Fermyon Cloud accounts personal-access-tokens API
  slug: open-fermyon-personal-access-tokens-api
- collection_type: open
  name: Fermyon Cloud accounts revisions API
  slug: open-fermyon-revisions-api
- collection_type: open
  name: Fermyon Cloud accounts sql-databases API
  slug: open-fermyon-sql-databases-api
- collection_type: open
  name: Fermyon Cloud accounts variable-pairs API
  slug: open-fermyon-variable-pairs-api
- collection_type: open
  name: Fermyon Cloud API
  slug: open-fermyon
common:
- group: other
  href: https://artifacts.apis.io/fermyon/capabilities/fermyon-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fermyon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fermyon/agentic-access/fermyon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fermyon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fermyon/security/fermyon-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fermyon-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fermyon/security/fermyon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fermyon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fermyon/authentication/fermyon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fermyon-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fermyon
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fermyon
- group: start
  title: ''
  type: Portal
  url: https://developer.fermyon.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fermyon.com/spin/v3/quickstart
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.fermyon.com/spin/v3/quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.fermyon.com/blog/index
- group: company
  title: ''
  type: Website
  url: https://www.fermyon.com/
- group: build
  href: https://artifacts.apis.io/fermyon/packages/fermyon-packages.yml
  title: ''
  type: Packages
  url: packages/fermyon-packages.yml
- group: build
  href: https://artifacts.apis.io/fermyon/packages/fermyon-packages.yml
  title: ''
  type: SDKs
  url: packages/fermyon-packages.yml
- group: build
  href: https://artifacts.apis.io/fermyon/cli/fermyon-cli.yml
  title: ''
  type: CLI
  url: cli/fermyon-cli.yml
- group: agent
  href: https://artifacts.apis.io/fermyon/well-known/fermyon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fermyon-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fermyon/well-known/fermyon-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fermyon-security.txt
- group: auth
  href: https://artifacts.apis.io/fermyon/security/fermyon-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fermyon-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/fermyon/llms/fermyon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fermyon-llms.txt
- group: agent
  href: https://artifacts.apis.io/fermyon/mcp/fermyon-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/fermyon-mcp.yml
- group: design
  href: https://artifacts.apis.io/fermyon/conformance/fermyon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fermyon-conformance.yml
- group: design
  href: https://artifacts.apis.io/fermyon/conventions/fermyon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fermyon-conventions.yml
- group: design
  href: https://artifacts.apis.io/fermyon/lifecycle/fermyon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fermyon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fermyon/data-model/fermyon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fermyon-data-model.yml
- group: operate
  href: https://artifacts.apis.io/fermyon/changelog/fermyon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fermyon-changelog.yml
- group: agent
  href: https://artifacts.apis.io/fermyon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/fermyon/plans/fermyon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fermyon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fermyon/rate-limits/fermyon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fermyon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fermyon/finops/fermyon-finops.yml
  title: ''
  type: FinOps
  url: finops/fermyon-finops.yml
- group: build
  href: https://artifacts.apis.io/fermyon/collections/fermyon.postman_collection.json
  title: ''
  type: Postman
  url: collections/fermyon.postman_collection.json
- group: docs
  title: ''
  type: APIReference
  url: https://developer.fermyon.com/cloud/rest-api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.fermyon.com/
- group: start
  title: ''
  type: Quickstart
  url: https://developer.fermyon.com/cloud/quickstart
- group: operate
  title: ''
  type: Support
  url: https://developer.fermyon.com/cloud/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fermyon.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://cloud.fermyon.com/?signup
- group: start
  title: ''
  type: Login
  url: https://cloud.fermyon.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fermyon.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fermyon.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/fermyon/terms/fermyon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fermyon-terms-of-service.yml
created: '2025-02-08'
description: Fermyon Wasm Functions is a multi-tenant, hosted, globally distributed engine for serverless functions running on Akamai Cloud, the most distributed cloud network. Fermyon is the company behind the Spin Framework and SpinKube, providing tools and runtimes for building and operating WebAssembly-based serverless applications.
finops:
- has_sources: true
  method: derived
  name: Fermyon Finops
  primary_unit: subscription
  service_category: ''
  slug: fermyon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fermyon.png
layout: provider
modified: '2026-09-09'
name: Fermyon
nav: Providers
network: true
overview: 'Fermyon publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounts API, Apps API, Auth Tokens API, and 12 more. Tagged areas include Compute, Functions, WebAssembly, Serverless, and Edge Computing.


  The Fermyon catalog on APIs.io includes 1 Spectral governance ruleset.


  Fermyon''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, CLI, changelog, and 33 more developer resources.'
plans:
- name: Fermyon Plans Pricing
  plan_count: 3
  slug: fermyon-plans-pricing
- name: Fermyon Price Estimates
  plan_count: 0
  slug: fermyon-price-estimates
random_paper: 14
rate_limits:
- limit_count: 15
  name: Fermyon Rate Limits
  slug: fermyon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Fermyon API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: fermyon-rules
score:
  band: strong
  composite: 58.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.54
  coverage:
    artifact_dirs: 34
    catalog_earned: 63.5
    catalog_earned_first_party: 24.0
    catalog_gap: 51.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 50.5
    developer_ergonomics: 74.4
    discoverability: 75.0
    operational_transparency: 57.1
  previous_composite: 58.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 14
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/fermyon/fermyon-2026-06-20T181140.png
security:
- kind: authentication
  name: Fermyon Authentication
  slug: fermyon-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Fermyon Domain Security
  slug: fermyon-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Fermyon Vulnerability Disclosure
  slug: fermyon-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: fermyon-authenticate-to-fermyon-cloud
  slug: fermyon-authenticate-to-fermyon-cloud
- name: fermyon-deploy-a-spin-application
  slug: fermyon-deploy-a-spin-application
- name: fermyon-provision-and-link-cloud-state
  slug: fermyon-provision-and-link-cloud-state
- name: fermyon-roll-back-a-deployment
  slug: fermyon-roll-back-a-deployment
slug: fermyon
tags:
- Compute
- Functions
- WebAssembly
- Serverless
- Edge Computing
- Serverless Functions
- Spin
- Developer Tools
website: https://www.fermyon.com/
---
