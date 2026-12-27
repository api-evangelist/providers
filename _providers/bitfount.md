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
api_count: 1
apis:
- description: The Bitfount Python SDK wraps the Bitfount REST API (hub.bitfount.com) to connect data sources as pods, run federated tasks and algorithms, and manage models and datasets across a federated data colla
  name: Bitfount SDK & REST API
  slug: bitfount-sdk-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://bitfount.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.bitfount.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bitfount.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bitfount.com/api/bitfount
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bitfount.com/guides/getting-started/about-bitfount
- group: company
  title: ''
  type: Blog
  url: https://www.bitfount.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bitfount
- group: start
  title: ''
  type: SignUp
  url: https://hub.bitfount.com/signup
- group: start
  title: ''
  type: Login
  url: https://bitfount.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bitfount.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://trust.bitfount.com/
- group: build
  href: https://artifacts.apis.io/bitfount/packages/bitfount-packages.yml
  title: ''
  type: Packages
  url: packages/bitfount-packages.yml
- group: build
  href: https://artifacts.apis.io/bitfount/packages/bitfount-packages.yml
  title: ''
  type: SDKs
  url: packages/bitfount-packages.yml
- group: auth
  href: https://artifacts.apis.io/bitfount/authentication/bitfount-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bitfount-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bitfount/security/bitfount-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitfount-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bitfount/security/bitfount-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bitfount-trust-center.yml
- group: design
  href: https://artifacts.apis.io/bitfount/conformance/bitfount-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bitfount-conformance.yml
- group: design
  href: https://artifacts.apis.io/bitfount/lifecycle/bitfount-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bitfount-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/bitfount/changelog/bitfount-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bitfount-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bitfount/llms/bitfount-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bitfount-llms.txt
- group: other
  href: https://artifacts.apis.io/bitfount/privacy/bitfount-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bitfount-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bitfount/compliance/bitfount-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bitfount-compliance.yml
created: '2026-07-17'
description: Bitfount is a full-stack federated AI and data science platform that lets organisations train, fine-tune, evaluate, and run inference on sensitive data without moving it. Instead of centralising data, Bitfount "sends the AI model to the data" — datasets stay behind the owner's firewall on their own infrastructure at all times, protected by built-in privacy-enhancing technologies (differential privacy, private set intersection). Developers work through the open-source Bitfount Python SDK (typed wrappers around the Bitfount REST API on hub.bitfount.com), a no-code desktop app, or a Docker pod image. Typical use cases include federated learning, federated evaluation, clinical trials, biomedical research, trusted research environments, and cross-party data partnerships. Backed by speedinvest.
image: https://raw.githubusercontent.com/api-evangelist/bitfount/refs/heads/main/apis.yml
layout: provider
modified: '2026-07-18'
name: Bitfount
nav: Providers
network: true
overview: 'Bitfount is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Federated Learning, Machine Learning, Data Science, and Privacy.


  Bitfount''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, changelog, and 15 more developer resources.'
random_paper: 35
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.56
      facet: regulatory
      mean: 12.1
      score: 15.8
      weight: 0.15
    base: 27.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 28.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bitfount/bitfount-2026-07-25T203150.png
security:
- kind: authentication
  name: Bitfount Authentication
  slug: bitfount-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Bitfount Domain Security
  slug: bitfount-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Bitfount Trust Center
  slug: bitfount-trust-center
  summary_line: ISO 27001
slug: bitfount
tags:
- Company
- Federated Learning
- Machine Learning
- Data Science
- Privacy
- Artificial Intelligence
- Healthcare
- Python SDK
- Data Collaboration
website: https://bitfount.com
---
