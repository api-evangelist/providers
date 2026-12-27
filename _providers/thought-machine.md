---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Vault Core is Thought Machine's cloud-native core banking engine. Its API surface spans a REST Core API for external integrations (channels, CRM, operator UI), a Posting API that manages financial mov
  name: Thought Machine Vault Core API
  slug: vault-core
- description: Vault Payments is Thought Machine's cloud-native payments processing platform, able to run card, instant, batch clearing and cross-border payment types across schemes and regions. Payments are nativel
  name: Thought Machine Vault Payments API
  slug: vault-payments
artifact_total: 6
asyncapis:
- description: ''
  name: Thought Machine Streaming Events
  slug: thought-machine-streaming-events
common:
- group: company
  title: ''
  type: Website
  url: https://www.thoughtmachine.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.thoughtmachine.net/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.thoughtmachine.net/
- group: company
  title: ''
  type: Blog
  url: https://www.thoughtmachine.net/blog
- group: operate
  title: ''
  type: Support
  url: https://www.thoughtmachine.net/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thought-machine
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thoughtmachine.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thoughtmachine.net/api-terms
- group: start
  href: https://artifacts.apis.io/thought-machine/sandbox/thought-machine-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/thought-machine-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/thought-machine/well-known/thought-machine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thought-machine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/thought-machine/authentication/thought-machine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thought-machine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/thought-machine/scopes/thought-machine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/thought-machine-scopes.yml
- group: design
  href: https://artifacts.apis.io/thought-machine/conformance/thought-machine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thought-machine-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.thoughtmachine.net/
- group: auth
  href: https://artifacts.apis.io/thought-machine/security/thought-machine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thought-machine-domain-security.yml
- group: design
  href: https://artifacts.apis.io/thought-machine/lifecycle/thought-machine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/thought-machine-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/thought-machine/asyncapi/thought-machine-streaming-events.yml
  title: ''
  type: Events
  url: asyncapi/thought-machine-streaming-events.yml
- group: agent
  href: https://artifacts.apis.io/thought-machine/llms/thought-machine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thought-machine-llms.txt
- group: commercial
  href: https://artifacts.apis.io/thought-machine/terms/thought-machine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thought-machine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thought-machine/privacy/thought-machine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thought-machine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/thought-machine/eligibility/thought-machine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/thought-machine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/thought-machine/data-license/thought-machine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thought-machine-data-license.yml
created: '2026-08-02'
description: 'Thought Machine is a London-headquartered cloud-native core banking technology company founded in 2014 by Paul Taylor, with offices in New York and Singapore. It builds Vault Core, a universal product engine in which every banking product — mortgages, loans, deposits, credit cards, wallets and Islamic finance products — is expressed as a developer-written smart contract executed against a real-time ledger, and Vault Payments, a cloud-native payments processing platform that natively represents payments as ISO 20022 messages and runs card, instant (FedNow, UK New Payments Architecture, SEPA Instant), batch clearing and cross-border rails. Both products are API-first: Vault Core exposes a REST Core API, a Posting API for financial movements, a Kafka-based Streaming API that emits accounting, balance and customer events in real time, a Migration API for legacy core data, and a Contracts API for smart-contract functions. Deployment is SaaS or bank-hosted on AWS, Azure, GCP, IBM
  Cloud, OpenShift or hybrid. Clients include Lloyds Banking Group, Standard Chartered (Mox), JPMorgan Chase, SEB, ING Poland, Intesa Sanpaolo, Kiwibank, Lunar and Judo Bank. The developer documentation and API reference are published behind a partner login at docs.thoughtmachine.net; a separate TM Sandbox API programme is available by application.'
image: https://cdn.prod.website-files.com/6371f3e94a645913703e255a/6371f3e94a645953333e28d3_TM_Logo_Black%20.svg
layout: provider
modified: '2026-08-02'
name: Thought Machine
nav: Providers
network: true
overview: 'Thought Machine is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Core Banking, Financial Services, and Payments.


  The Thought Machine catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Thought Machine''s developer surface includes documentation, engineering blog, support, sandbox, authentication, and 17 more developer resources.'
random_paper: 21
scopes:
- name: Thought Machine Scopes
  scope_count: 5
  slug: thought-machine-scopes
  summary_line: 5 scopes · authorizationCode/clientCredentials/deviceCode
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 20.4
      score: 28.3
      weight: 0.15
    base: 32.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.77
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 33.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thought-machine/thought-machine-2026-09-02T163605.png
security:
- kind: authentication
  name: Thought Machine Authentication
  slug: thought-machine-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Thought Machine Domain Security
  slug: thought-machine-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: thought-machine
tags:
- Company
- Banking
- Core Banking
- Financial Services
- Payments
- Cloud-Native
- Smart Contracts
- ISO 20022
- Ledger
- Fintech
- United Kingdom
website: https://www.thoughtmachine.net/
---
