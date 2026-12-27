---
access_model:
  confidence: medium
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 7.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HTTP-based REST interface over TLS 1.3 with mutual TLS to Utimaco u.trust General Purpose HSMs (SecurityServer), stateless per request, which Utimaco says is specified in OpenAPI. The RCAPI Server run
  name: Utimaco REST Cryptography API (RCAPI)
  slug: rest-cryptography-api
- description: Native client-library programming interfaces to Utimaco u.trust Anchor / CryptoServer general-purpose HSMs, documented on the public GP HSM documentation site (PKCS#11 R3 developer guide, CXI, JCE and
  name: Utimaco GP HSM Cryptographic APIs (PKCS#11, CXI, JCE, CSP/CNG)
  slug: gp-hsm-cryptographic-apis
artifact_total: 7
common:
- group: start
  href: https://artifacts.apis.io/utimaco/sandbox/utimaco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/utimaco-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://utimaco.com/use-cases
- group: auth
  href: https://artifacts.apis.io/utimaco/authentication/utimaco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utimaco-authentication.yml
- group: design
  href: https://artifacts.apis.io/utimaco/errors/utimaco-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/utimaco-error-codes.yml
- group: design
  href: https://artifacts.apis.io/utimaco/conformance/utimaco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utimaco-conformance.yml
- group: agent
  href: https://artifacts.apis.io/utimaco/llms/utimaco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utimaco-llms.txt
- group: other
  href: https://artifacts.apis.io/utimaco/hosts/utimaco-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/utimaco-hosts.yml
- group: build
  href: https://artifacts.apis.io/utimaco/integrations/utimaco-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/utimaco-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/utimaco/vendors/utimaco-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/utimaco-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://utimaco.com/news/events
- group: other
  title: ''
  type: Leadership
  url: https://utimaco.com/about-us/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://utimaco.com/news/blog-posts/key-management-without-prem-setup
- group: auth
  href: https://artifacts.apis.io/utimaco/security/utimaco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/utimaco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/utimaco/security/utimaco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utimaco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utimaco.com/
- group: docs
  title: ''
  type: Documentation
  url: https://utimaco.com/data-protection/software-development-kit
- group: operate
  title: ''
  type: Support
  url: https://utimaco.com/support
- group: start
  title: ''
  type: Login
  url: https://support.hsm.utimaco.com/
- group: company
  title: ''
  type: Blog
  url: https://utimaco.com/news/blog-posts
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utimaco.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utimaco.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://utimaco.com/company/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/utimaco/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Utimaco
created: '2026-12-24'
description: Utimaco (Utimaco Management Services GmbH, headquartered in Aachen, Germany) is a cybersecurity vendor that makes hardware security modules (HSMs), key management, encryption and quantum-safe cryptography products. Its lineup covers general-purpose HSMs such as the u.trust GP HSM and CryptoServer, payment HSMs such as CryptoSec, the CryptoServer and u.trust software development kits for building on its HSMs, and Trust as a Service cloud offerings including HSM-as-a-service, enterprise key management, timestamping, eInvoice signing and payment HSM services. It protects data, identities, payments, AI workloads and critical infrastructure.
image: https://utimaco.com/sites/default/files/2025-09/utimaco-logo-blue-social-sharing.png
layout: provider
modified: '2026-12-24'
name: Utimaco
nav: Providers
network: true
overview: 'Utimaco is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Hardware Security Modules, Key Management, and Encryption.


  Utimaco''s developer surface includes sandbox, authentication, getting-started guide, documentation, support, engineering blog, YouTube channel, and 17 more developer resources.'
plans:
- name: Utimaco Plans Pricing
  plan_count: 0
  slug: utimaco-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Utimaco Rate Limits
  slug: utimaco-rate-limits
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 26.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.93
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Utimaco Authentication
  slug: utimaco-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Utimaco Domain Security
  slug: utimaco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Utimaco Trust Center
  slug: utimaco-trust-center
  summary_line: PCI DSS, FedRAMP, GDPR, FIPS 140
slug: utimaco
tags:
- Company
- Cybersecurity
- Hardware Security Modules
- Key Management
- Encryption
- Post-Quantum Cryptography
- Payments Security
website: https://utimaco.com/
---
