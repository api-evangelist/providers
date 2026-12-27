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
- description: REST API for the CipherTrust Manager control plane. Manages encryption keys, secrets, certificates, tokenization, users, connections, and policies. Base path /api/v1 with JWT bearer authentication obt
  name: CipherTrust Manager REST API
  slug: ciphertrust-manager-rest-api
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://cpl.thalesgroup.com/blog/feed
- group: other
  href: https://artifacts.apis.io/ciphertrust/hosts/ciphertrust-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ciphertrust-hosts.yml
- group: other
  href: https://artifacts.apis.io/ciphertrust/vendors/ciphertrust-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ciphertrust-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://cpl.thalesgroup.com/about-us/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://cpl.thalesgroup.com/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/get_started/index.html
- group: auth
  href: https://artifacts.apis.io/ciphertrust/security/ciphertrust-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ciphertrust-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ciphertrust/security/ciphertrust-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ciphertrust-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cpl.thalesgroup.com/encryption/ciphertrust-manager
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/index.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/reference/index.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThalesGroup
- group: operate
  title: ''
  type: Support
  url: https://supportportal.thalesgroup.com
- group: auth
  href: https://artifacts.apis.io/ciphertrust/authentication/ciphertrust-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ciphertrust-authentication.yml
- group: build
  href: https://artifacts.apis.io/ciphertrust/packages/ciphertrust-packages.yml
  title: ''
  type: Packages
  url: packages/ciphertrust-packages.yml
- group: build
  href: https://artifacts.apis.io/ciphertrust/packages/ciphertrust-packages.yml
  title: CipherTrust official clients (Terraform, Ansible, PowerShell)
  type: SDKs
  url: packages/ciphertrust-packages.yml
- group: agent
  href: https://artifacts.apis.io/ciphertrust/well-known/ciphertrust-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ciphertrust-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ciphertrust/well-known/ciphertrust-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ciphertrust-security.txt
- group: auth
  title: ''
  type: Security
  url: https://cpl.thalesgroup.com/technical-support/how-to-report-a-security-vulnerability
- group: design
  href: https://artifacts.apis.io/ciphertrust/conformance/ciphertrust-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ciphertrust-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://cpl.thalesgroup.com/encryption/ciphertrust-manager
- group: company
  title: ''
  type: Blog
  url: https://cpl.thalesgroup.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://cpl.thalesgroup.com/encryption/ciphertrust-manager#pricing
- group: start
  title: ''
  type: SignUp
  url: https://cpl.thalesgroup.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/legal/privacy.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/thalesgroup/workspace/ciphertrust
coverage:
  checked: '2026-10-04'
  detail: Documentation pages are rendered via JavaScript and provide no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://docs-cybersec.thalesgroup.com/bundle/latest-cdsp-cm/page/reference/index.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: CipherTrust Manager is Thales's centralized key- and data-security management platform and the control plane of the CipherTrust Data Security Platform (CDSP). It provides a unified plane for encryption key lifecycle management, secrets management, certificates, tokenization, data discovery, and policy enforcement across on-premises, hybrid, and multi-cloud environments including AWS, Azure, and Google Cloud, with HSM/KMIP integration, Kubernetes and DevSecOps support, role-based access controls, and post-quantum cryptography readiness. Developers and platform teams automate it through a REST API (base path /api/v1, JWT bearer authentication), an official HashiCorp Terraform provider (ThalesGroup/ciphertrust), an Ansible collection, and PowerShell orchestration modules, plus Application Protection SDKs for embedding encryption, key management, and tokenization in apps.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ciphertrust.png
layout: provider
modified: '2026-10-06'
name: CipherTrust
nav: Providers
network: true
overview: 'CipherTrust is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Encryption, Key Management, and Secrets Management.


  CipherTrust''s developer surface includes getting-started guide, documentation, API reference, support, authentication, engineering blog, pricing, and 21 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.78
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 35.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ciphertrust/ciphertrust-2026-07-25T205401.png
security:
- kind: authentication
  name: CipherTrust Authentication
  slug: ciphertrust-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CipherTrust Domain Security
  slug: ciphertrust-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CipherTrust Vulnerability Disclosure
  slug: ciphertrust-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ciphertrust
tags:
- Company
- Security
- Encryption
- Key Management
- Secrets Management
- Data Protection
- Cryptography
- Tokenization
- Compliance
- KMIP
website: https://cpl.thalesgroup.com/encryption/ciphertrust-manager
---
