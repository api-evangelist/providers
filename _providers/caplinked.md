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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful JSON API for CapLinked virtual data rooms, secured by HMAC-SHA256 request signing. Manage organizations, teams, workspaces, folders, files, groups, permissions, uploads, downloads, watermarks,
  name: CapLinked API
  slug: caplinked-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/caplinked/security/caplinked-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/caplinked-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/caplinked/security/caplinked-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caplinked-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caplinked.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.caplinked.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.caplinked.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.caplinked.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://developer.caplinked.com/signup
- group: start
  title: ''
  type: Login
  url: https://developer.caplinked.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/caplinked
- group: company
  title: ''
  type: Blog
  url: https://www.caplinked.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.caplinked.com/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.caplinked.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.caplinked.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.caplinked.com/company/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.caplinked.com/company/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.caplinked.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.caplinked.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.caplinked.com/api-changelog
- group: operate
  href: https://artifacts.apis.io/caplinked/changelog/caplinked-changelog.yml
  title: CapLinked API changelog (structured)
  type: ChangeLog
  url: changelog/caplinked-changelog.yml
- group: build
  href: https://artifacts.apis.io/caplinked/packages/caplinked-packages.yml
  title: ''
  type: Packages
  url: packages/caplinked-packages.yml
- group: build
  href: https://artifacts.apis.io/caplinked/packages/caplinked-packages.yml
  title: ''
  type: SDKs
  url: packages/caplinked-packages.yml
- group: auth
  href: https://artifacts.apis.io/caplinked/authentication/caplinked-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caplinked-authentication.yml
- group: design
  href: https://artifacts.apis.io/caplinked/conventions/caplinked-conventions.yml
  title: ''
  type: Conventions
  url: conventions/caplinked-conventions.yml
- group: design
  href: https://artifacts.apis.io/caplinked/data-model/caplinked-data-model.yml
  title: ''
  type: DataModel
  url: data-model/caplinked-data-model.yml
- group: start
  href: https://artifacts.apis.io/caplinked/sandbox/caplinked-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/caplinked-sandbox.yml
- group: design
  href: https://artifacts.apis.io/caplinked/lifecycle/caplinked-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/caplinked-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/caplinked/conformance/caplinked-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caplinked-conformance.yml
- group: agent
  href: https://artifacts.apis.io/caplinked/mcp/caplinked-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/caplinked-mcp.yml
- group: agent
  href: https://artifacts.apis.io/caplinked/llms/caplinked-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caplinked-llms.txt
- group: other
  href: https://artifacts.apis.io/caplinked/privacy/caplinked-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/caplinked-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/caplinked/compliance/caplinked-compliance.yml
  title: ''
  type: Attestations
  url: compliance/caplinked-compliance.yml
created: '2026-07-17'
description: 'CapLinked is a secure virtual data room (VDR) provider used for M&A, fundraising, due diligence, audits, and other confidential document workflows. The CapLinked API is a RESTful, JSON API secured by HMAC-SHA256 request signing (TLS + signed requests) that lets developers embed CapLinked''s information-security controls into their own applications: protect and encrypt files in secure cloud storage, configure Access Control List (ACL) privileges, apply enterprise Digital Rights Management (DRM) to Microsoft Office and PDF files, generate dynamic watermarks, produce exhaustive activity and audit-trail reports, and run OCR-backed search over stored files. The API models an Organization > Team > Workspace hierarchy containing Folders, Files, Groups, Permissions, Activities, Uploads, Downloads, and Watermarks, and ships official SDKs for Node.js, Ruby, PHP, C#/.NET, and Python. It supports search, pagination, and filtering.'
image: https://www.caplinked.com/wp-content/uploads/2022/03/Caplinked-Logo-299x80-e1541700266853.png
layout: provider
modified: '2026-07-18'
name: Caplinked
nav: Providers
network: true
overview: 'Caplinked is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Virtual Data Room, Document Security, File Sharing, and Due Diligence.


  Caplinked''s developer surface includes documentation, getting-started guide, signup flow, engineering blog, pricing, support, changelog, and 24 more developer resources.'
random_paper: 19
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.69
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 29.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fisma
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/caplinked/caplinked-2026-07-25T204422.png
security:
- kind: authentication
  name: Caplinked Authentication
  slug: caplinked-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Caplinked Domain Security
  slug: caplinked-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Caplinked Trust Center
  slug: caplinked-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, HITECH, PCI SAQ-D, FISMA, EU-U.S. Privacy Shield
slug: caplinked
tags:
- Company
- Virtual Data Room
- Document Security
- File Sharing
- Due Diligence
- Mergers and Acquisitions
- Digital Rights Management
- Compliance
- Security
website: https://caplinked.com
---
