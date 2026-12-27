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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JWT-authenticated Virgil Cloud services — Cards (public key + identity management), Keyknox (private-key storage), Pythia (password PRF) and PFS (perfect-forward-secrecy messaging). Consumed through t
  name: Virgil Cloud API
  slug: virgil-cloud-api
artifact_total: 3
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.virgilsecurity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.virgilsecurity.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.virgilsecurity.com/docs/platform/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.virgilsecurity.com/docs/e3kit/get-started/quickstart/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VirgilSecurity
- group: company
  title: ''
  type: Blog
  url: https://virgilsecurity.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://virgilsecurity.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://virgilsecurity.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.virgilsecurity.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.virgilsecurity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://virgilsecurity.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://virgilsecurity.com/privacy-policy/
- group: build
  href: https://artifacts.apis.io/virgil-security/packages/virgil-security-packages.yml
  title: ''
  type: Packages
  url: packages/virgil-security-packages.yml
- group: build
  href: https://artifacts.apis.io/virgil-security/packages/virgil-security-packages.yml
  title: ''
  type: SDKs
  url: packages/virgil-security-packages.yml
- group: build
  href: https://artifacts.apis.io/virgil-security/cli/virgil-security-cli.yml
  title: ''
  type: CLI
  url: cli/virgil-security-cli.yml
- group: auth
  href: https://artifacts.apis.io/virgil-security/authentication/virgil-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/virgil-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/virgil-security/conventions/virgil-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/virgil-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/virgil-security/conformance/virgil-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/virgil-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/virgil-security/lifecycle/virgil-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/virgil-security-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/virgil-security/llms/virgil-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/virgil-security-llms.txt
- group: auth
  href: https://artifacts.apis.io/virgil-security/security/virgil-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/virgil-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.virgilsecurity.com/
- group: commercial
  href: https://artifacts.apis.io/virgil-security/terms/virgil-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/virgil-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/virgil-security/privacy/virgil-security-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/virgil-security-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/virgil-security/eligibility/virgil-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/virgil-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/virgil-security/ai-preferences/virgil-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/virgil-security-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/virgil-security/data-license/virgil-security-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/virgil-security-data-license.yml
created: '2026-07-17'
description: Virgil Security is an end-to-end encryption and key-management platform for developers. It ships client SDKs and JWT-authenticated cloud services that let applications add end-to-end encryption for messaging and files (E3Kit), breach-proof password and data protection using Password-Hardened Encryption and the Pythia PRF protocol (PureKit), secure private-key storage and sync (Keyknox), Double Ratchet perfect-forward-secrecy messaging (Ratchet), and IoT device security and provisioning (IoTKit). The platform's Virgil Cards service manages public keys and identities, and its cryptography runs client-side so providers never hold plaintext, helping teams meet HIPAA, GDPR and PCI DSS requirements. SDKs are published for JavaScript/TypeScript, Python, Go, Java, Swift, PHP, Ruby, .NET and C/C++, with a Go CLI for account and key management.
image: https://virgilsecurity.com/images/virgil_800x500.png
layout: provider
modified: '2026-07-21'
name: Virgil Security
nav: Providers
network: true
overview: 'Virgil Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Encryption, End-to-End Encryption, and Cryptography.


  Virgil Security''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, pricing, signup flow, and 20 more developer resources.'
random_paper: 26
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 30.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.02
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 72.1
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.0
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/virgil-security/virgil-security-2026-09-02T165954.png
security:
- kind: authentication
  name: Virgil Security Authentication
  slug: virgil-security-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Virgil Security Domain Security
  slug: virgil-security-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: virgil-security
tags:
- Company
- Security
- Encryption
- End-to-End Encryption
- Cryptography
- Key Management
- Authentication
- Passwords
- IoT Security
- Developer Tools
website: http://www.virgilsecurity.com/
---
